.. _knowledge-base-research-vlc-android-android-17:

========================
vlc-android y Android 17
========================

:Responsabilidad: identificar los flujos de vlc-android que afectan los cambios de Android 17 y vincularlos con los artefactos existentes de ehangor, con la evidencia de cada afirmación.
:Estado: análisis estático del 2026-11-26, cualificado el 2026-11-27 (instrucción ehangor 1.1.0, §8). No se compiló ni se instaló vlc-android, y no se probó en ningún dispositivo: ninguna afirmación de este documento es un resultado de ejecución.
:Referencia: ``https://github.com/videolan/vlc-android``, rama ``master`` en ``17fbcc953672310797009931f5945fe4dfaf8c2c`` (2026-11-26). Licencia GPL v2 (archivo ``COPYING``). Solo se citan rutas y commits; no se copia código.
:Alcance de la inspección: el clon es completo, pero eso no significa que se leyera entero. El árbol tiene 2 602 archivos versionados (2 487 en ``application/`` y ``medialibrary/``) y la rama, 18 448 commits alcanzables. Se leyeron solo los archivos y el commit que se citan; en el resto solo se buscaron patrones, con los resultados de las :doc:`búsquedas de ausencia </quality/experiments/android-17-absence-searches>`.
:Regla aplicada: según la instrucción ehangor 1.0.0, §30, la investigación de aplicaciones externas es una fuente de descubrimiento y no la autoridad del alcance, y no se crean UC por componente técnico. Este documento **no crea identificadores de UC** ni modifica los existentes: cada flujo de vlc-android se vincula con un UC, un requisito suplementario o un horizonte ya existentes, o se declara sin correspondencia.
:Documento relacionado: :doc:`LibVLCSharp en Android y Android 17 </knowledge-base/research/libvlcsharp-android-17>`. vlc-android usa libvlc de VideoLAN como dependencia Maven (``org.videolan.android:libvlc-all``). No se comprobó que sea el mismo binario que el paquete NuGet que usa LibVLCSharp.

1. «Android 17» frente a «API 17»
---------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Sentido
     - Presencia en vlc-android
   * - **Android 17** (API 37)
     - **Ninguna.** No hay ``targetSdk`` ni ``compileSdk`` 37 ni comprobaciones de versión superiores a ``UPSIDE_DOWN_CAKE`` (API 34): no aparecen 35, 36 ni 37 en ``SDK_INT`` ni en ``VERSION_CODES``. Ningún commit menciona Android 17 en el sentido de API 37
   * - **API 17** (Jelly Bean MR1)
     - Sí. ``minSdk`` es 17 con libvlc 3 y 23 con libvlc 4 (``build-logic/src/main/kotlin/vlc.android.application.gradle.kts``); hay 32 líneas con ``JELLY_BEAN_MR1`` en 30 archivos de ``application/`` y ``medialibrary/`` (``git grep``, código de salida 0, recontado el 2026-11-27). El único commit que cita «Android 17», ``afc6b8df9`` (2018-01-26, «No Renderer change in player before Android 17»), se refiere a API 17: modifica ``DisplayManager.kt`` y ``VideoPlayerActivity``

2. Plataforma declarada
-----------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Valor
     - Evidencia
   * - ``targetSdk`` y ``compileSdk``
     - 36
     - ``build.gradle.kts``, ``settings.gradle.kts``, ``build-logic/…``
   * - libvlc
     - ``3.7.8`` (libvlc 3) o ``4.0.0-eap29`` (libvlc 4), dependencia Maven ``org.videolan.android:libvlc-all``
     - ``build.gradle.kts``, ``application/vlc-android/build.gradle.kts``
   * - medialibrary
     - ``0.13.25`` o ``0.13.22-vlc4``
     - ``build.gradle.kts``
   * - Servicios en primer plano
     - ``PlaybackService`` (``mediaPlayback``), ``MediaParsingService`` (``dataSync``), ``DebugLogService`` y ``RemoteAccessService`` (``specialUse``)
     - ``application/vlc-android/AndroidManifest.xml``, ``application/remote-access-server/src/main/AndroidManifest.xml``
   * - Permisos de red declarados
     - ``INTERNET``, ``ACCESS_NETWORK_STATE``, ``CHANGE_NETWORK_STATE``. No declara ``ACCESS_LOCAL_NETWORK`` ni ningún permiso del grupo ``NEARBY_DEVICES``
     - Ídem

Con ``targetSdk`` 36, los cambios de Android 17 limitados a las apps con API 37 **no se aplican hoy** a vlc-android. Sí se aplican los cambios de Android 17 para todas las apps cuando se ejecuta en Android 17.

3. Flujos de vlc-android y su vínculo con ehangor
-------------------------------------------------

ehangor no tiene un UC de reproducción: la reproducción integrada es el horizonte H8, un «objetivo por cualificar» (:doc:`hoja de ruta </product/product-roadmap>`). Android es el horizonte H3. Los flujos de reproducción de vlc-android se vinculan, por tanto, con H8 y no con un UC.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Flujo de vlc-android
     - Evidencia
     - Vínculo con ehangor
   * - **Reproducción en segundo plano**
     - ``PlaybackService.kt``: al recibir ``MediaPlayer.Event.Playing`` pide el foco de audio (``changeAudioFocus(true)``), adquiere el wake lock y después llama a ``showNotification()``, que pasa el servicio a primer plano con ``startForegroundCompat(…, FOREGROUND_SERVICE_TYPE_MEDIA_PLAYBACK)``. ``VLCAudioFocusHelper.kt`` solo marca el foco como obtenido si el resultado es ``AUDIOFOCUS_REQUEST_GRANTED``; si no, no reintenta ni detiene la reproducción. ``startForegroundCompat`` (``application/resources/…/Extensions.kt``) captura ``ForegroundServiceStartNotAllowedException`` y devuelve ``false``
     - Sin UC. H8 (segundo plano, mencionado en su objetivo)
   * - **Carga de bibliotecas nativas**
     - ``medialibrary/src/org/videolan/medialibrary/MedialibraryImpl.java``: ``System.loadLibrary("c++_shared")`` y ``System.loadLibrary("mla")``. No hay ``System.load(`` en ``application/`` ni en ``medialibrary/``. La carga de libvlc está en la dependencia Maven, no en este repositorio
     - :doc:`UC-27 </requirements/use-cases/uc-27-manage-media-dependencies>` (dependencias multimedia) y :doc:`SUP-C13 </requirements/supplementary-specification>` (bibliotecas nativas del paquete Android); diseño, Parte 3, §18.9
   * - **Descubrimiento y conexión en la red local**
     - Renderers: ``RendererDelegate.kt`` crea un ``RendererDiscoverer`` por cada servicio de ``RendererDiscoverer.list(libVlc)``. Recursos compartidos: ``NetworkProvider.kt`` llama a ``discoverNetworkShares()``. Acceso remoto: ``RemoteAccessServer.kt`` levanta un servidor Ktor en los puertos 8080 y 8443, o en otros libres, dentro del servicio ``specialUse`` «HTTP server»
     - Sin UC ni horizonte que lo cubra
   * - **Orientación del reproductor**
     - ``VideoPlayerActivity.kt`` y ``VideoPlayerOverlayDelegate.kt`` fijan ``requestedOrientation`` según la preferencia ``SCREEN_ORIENTATION``, que no se muestra en TV (``PreferenceVisibilityManager.kt``). El manifiesto declara ``resizeableActivity="true"`` y ``supportsPictureInPicture="true"``. No hay ninguna propiedad de exclusión de las restricciones en pantallas grandes (búsqueda de ``PROPERTY_COMPAT`` y ``ALLOW_RESTRICTED_RESIZABILITY``)
     - Sin UC. H8 (imagen en imagen, mencionada en su objetivo)
   * - **Análisis de la biblioteca en segundo plano**
     - ``MediaParsingService.kt``, servicio en primer plano ``dataSync`` que recorre carpetas con ``medialibrary.discover(…)``
     - Patrón comparable a la ejecución larga de :doc:`UC-03 </requirements/use-cases/uc-03-download-single-media>` en Android (H3). Solo es descubrimiento; no modifica UC-03
   * - **Abrir un archivo con VLC**
     - ``StartActivity`` recibe ``ACTION_VIEW`` (5 filtros en el manifiesto) y lanza la reproducción (``StartActivity.kt``)
     - :doc:`UC-25 </requirements/use-cases/uc-25-manage-downloaded-media>` A7: VLC es una de las aplicaciones de destino posibles
   * - **Notificación de reproducción**
     - ``NotificationHelper.createPlaybackNotification``; permiso ``POST_NOTIFICATIONS``
     - Mecanismo comparable al de :doc:`UC-28 </requirements/use-cases/uc-28-receive-operational-notifications>` en Android. Solo es descubrimiento
   * - **Tráfico en claro**
     - ``application/app/src/main/AndroidManifest.xml``: ``usesCleartextTraffic="true"``; no hay ``networkSecurityConfig``
     - Sin UC

4. Contraste con Android 17
---------------------------

Fuente: la documentación oficial de Android, en sus páginas «Behavior changes: all apps» y «Behavior changes: Apps targeting Android 17 or higher», consultadas el 2026-11-26. Los estados son:

- **Tratado:** el código cubre el cambio.
- **No tratado:** el repositorio no tiene código para el cambio.
- **Sin impacto en el código analizado:** el código no usa lo que el cambio afecta.
- **Indeterminado:** depende de algo que no está en el repositorio o que la documentación no precisa.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Cambio de Android 17
     - A quién aplica
     - Flujo afectado
     - Evidencia
     - Estado
   * - **Audio en segundo plano.** Fuera de un estado válido del ciclo de vida, la reproducción y los cambios de volumen fallan en silencio y el foco devuelve ``AUDIOFOCUS_REQUEST_FAILED``. La página no define qué es un estado válido. Con API 37 hace falta un servicio en primer plano con capacidad *while-in-use* (WIU), salvo con el permiso de alarmas exactas y ``USAGE_ALARM``
     - Todas las apps; más estricto con API 37
     - Reproducción en segundo plano
     - Hay foco de audio y un servicio ``mediaPlayback``, pero el foco se pide **antes** del intento de pasar a primer plano, y un fallo del foco no tiene tratamiento (§3)
     - **Indeterminado.** Hipótesis no verificada: si la reproducción empieza sin la app visible y antes de que el servicio esté en primer plano, el foco podría fallar y la app seguiría sin él. No se comprobó si ``mediaPlayback`` cumple la condición WIU
   * - **Permiso de red local** ``ACCESS_LOCAL_NETWORK`` (grupo ``NEARBY_DEVICES``) para descubrir y conectar con dispositivos de la red local, incluidos receptores de *casting*. Alternativa: selectores del sistema
     - Obligatorio con API 37
     - Descubrimiento y conexión en la red local
     - Sin el permiso y sin selectores del sistema (§2)
     - **No tratado.** Con ``targetSdk`` 36 no se exige. Si vlc-android pasa a API 37, el descubrimiento de renderers y de recursos compartidos queda dentro del propósito descrito. La documentación no precisa si afecta al servidor de acceso remoto (conexiones entrantes) ni qué tráfico concreto (mDNS, SMB, UPnP)
   * - **Orientación y redimensionado en pantallas grandes** (sw ≥ 600 dp): con API 37 desaparece la exclusión voluntaria que existía con API 36
     - Apps con API 37
     - Orientación del reproductor
     - Sin exclusión declarada (§3)
     - **Sin cambio previsible.** Con ``targetSdk`` 36 y sin exclusión, la restricción de Android 16 ya se aplicaría. Que vlc-android la trate de alguna forma no se comprobó
   * - **Carga dinámica segura de bibliotecas nativas:** todo archivo cargado con ``System.load()`` debe ser de solo lectura, o se lanza ``UnsatisfiedLinkError``
     - Apps con API 37
     - Carga de bibliotecas nativas
     - Solo ``System.loadLibrary``; no hay ``System.load(``
     - **Indeterminado:** la página no precisa ``System.loadLibrary``, y libvlc se carga desde la dependencia
   * - ``static final`` **inmutables** (reflexión: ``IllegalAccessException``; JNI: cierre de la app)
     - Apps con API 37
     - Todos
     - No hay ``getDeclaredField`` ni ``setAccessible`` en ``application/`` ni en ``medialibrary/``. El JNI de libvlc y de medialibrary no se revisó
     - **Sin impacto en el código Kotlin y Java analizado**; el código nativo queda **indeterminado**
   * - ``MessageQueue`` **sin bloqueos**: puede romper a quien accede por reflexión a sus campos privados
     - Apps con API 37
     - Todos
     - No hay referencias a ``android.os.MessageQueue``. Las 5 coincidencias de ``MessageQueue`` sin distinguir mayúsculas son una propiedad propia ``messageQueue`` (una ``LinkedBlockingQueue``) del servidor de acceso remoto. La versión anterior decía «sin referencias»; se corrigió con la :ref:`búsqueda reproducible <quality-experiments-android-17-absence-searches-2-afirmaciones-y-resultados>`
     - **Sin impacto en el código analizado**
   * - **Límites de memoria** según la RAM del dispositivo (salida ``REASON_OTHER`` con «MemoryLimiter:AnonSwap»)
     - Todas las apps
     - Reproducción y análisis de la biblioteca
     - Solo registra ``onTrimMemory`` (``VLCApplication.kt``); no consulta ``ApplicationExitInfo``
     - **Indeterminado**
   * - **Tráfico en claro**: retirada planificada de ``usesCleartextTraffic``, sustituido por un archivo de configuración de seguridad de red
     - Todas (futuro, aún no retirado)
     - Tráfico en claro
     - ``usesCleartextTraffic="true"`` sin ``networkSecurityConfig``
     - **No tratado**; hoy no es obligatorio
   * - **Transparencia de certificados por defecto y ECH**: ECH solo si la librería de red y el servidor lo admiten. Se configura con ``<domainEncryption>``
     - Apps con API 37
     - Clientes HTTP de la app (OkHttp y Retrofit en ``OpenSubtitleService.kt``, ``AutoUpdate.kt``, ``moviepedia``)
     - Sin configuración de seguridad de red
     - **Indeterminado**
   * - **Lanzamiento de actividades desde segundo plano con** ``IntentSender``: migrar de ``MODE_BACKGROUND_ACTIVITY_START_ALLOWED`` a ``…_ALLOW_IF_VISIBLE``
     - Apps con API 37
     - Notificación y widgets (``PendingIntent``)
     - No hay ``BACKGROUND_ACTIVITY_START`` ni ``setPendingIntent…BackgroundActivityStartMode``
     - **Sin impacto en el código analizado**
   * - **Bucle local entre perfiles**: bloqueado por defecto; dentro del mismo perfil no cambia
     - Todas
     - —
     - No se identificó tráfico de bucle local entre perfiles
     - **Sin impacto en el código analizado**

.. _knowledge-base-research-vlc-android-android-17-5-clasificacion-del-conocimiento:

5. Clasificación del conocimiento
---------------------------------

Los tipos son los de la :ref:`metodología de investigación externa <knowledge-base-methodology-external-research-2-tipos-de-conocimiento>` (instrucción ehangor 1.1.0, §32).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Tipo
     - Qué contiene en este documento
   * - ``SOURCE``
     - El repositorio en el commit indicado; las páginas oficiales de cambios de Android 17 (consultadas el 2026-11-26)
   * - ``EVIDENCE``
     - Rutas citadas en §2 a §4; las :doc:`búsquedas de ausencia </quality/experiments/android-17-absence-searches>` con su salida completa y sus códigos
   * - ``OBSERVATION`` de código fuente
     - ``PlaybackService.kt``, ``VLCAudioFocusHelper.kt``, ``Extensions.kt``, ``MedialibraryImpl.java``, ``RendererDelegate.kt``, ``NetworkProvider.kt``, ``RemoteAccessServer.kt``, ``VideoPlayerActivity.kt``, ``MediaParsingService.kt``, ``StartActivity.kt``
   * - ``OBSERVATION`` de configuración
     - ``targetSdk``, ``compileSdk`` y ``minSdk``; manifiestos, servicios y permisos (§2)
   * - ``OBSERVATION`` histórica
     - Commit ``afc6b8df9`` y el archivo ``NEWS``
   * - Documentación oficial
     - Primera columna de §4
   * - Afirmación de ausencia
     - Toda frase «no hay», «no declara» o «sin» de §1 a §4. Cada una remite a una búsqueda con población, patrón y código de salida
   * - ``INFERENCE``
     - Que los cambios exclusivos de API 37 no se apliquen hoy porque ``targetSdk`` es 36 (§2); los estados «No tratado» y «Sin impacto» de §4
   * - ``HYPOTHESIS``
     - Que el orden «foco de audio antes del servicio en primer plano» haga fallar el foco al empezar en segundo plano con Android 17 (§4)
   * - ``LIMITATION``
     - Análisis estático; libvlc y medialibrary nativas fuera del análisis; páginas oficiales específicas no consultadas (§7)
   * - Compatibilidad no comprobada
     - Toda la de §4: ninguna fila declara compatibilidad ni incompatibilidad
   * - Correspondencia con requisitos existentes
     - Columna «Vínculo con ehangor» de §3 y §6
   * - Aplicabilidad potencial (``DISCOVERY``)
     - §6: aporta evidencia a SUP-C13, H3, H8, UC-03, UC-25, UC-27 y UC-28 sin modificarlos
   * - Decisión pendiente
     - La fecha en que Google Play exigirá API 37 es una condición externa por comprobar (§7). Ninguna decisión del producto se toma aquí

6. Hallazgos para ehangor
-------------------------

Ninguno de estos hallazgos crea, acepta ni modifica un UC o un requisito. Cada uno indica a qué artefacto existente aporta evidencia:

1. :doc:`SUP-C13 </requirements/supplementary-specification>` fija el nivel de API objetivo de Google Play en 36. Cuando Google Play exija API 37, se aplicarán los cambios de la columna «Apps con API 37». La fecha de esa exigencia no aparece en las páginas consultadas: está pendiente.
2. **H8 (reproducción integrada).** Si se cualifica la reproducción en segundo plano, vlc-android muestra los elementos implicados: un servicio ``mediaPlayback``, el foco de audio y el orden entre los dos. Android 17 restringe precisamente ese orden y ese estado del ciclo de vida.
3. **H3 (Android) y la ejecución larga de** :doc:`UC-03 </requirements/use-cases/uc-03-download-single-media>`\ **.** vlc-android usa ``dataSync`` para su trabajo largo. Android 17 no publica cambios específicos para ``dataSync``. Los límites de memoria se aplican a todas las apps.
4. :doc:`UC-25 </requirements/use-cases/uc-25-manage-downloaded-media>` **A7.** VLC recibe ``ACTION_VIEW``. No se identificó ningún cambio de Android 17 que afecte a abrir un archivo con otra aplicación desde una app visible. La documentación consultada no lo trata de forma explícita.
5. :doc:`UC-27 </requirements/use-cases/uc-27-manage-media-dependencies>` **y diseño, §18.9.** Si ehangor carga en Android binarios nativos con ``System.load()``, es decir, desde una ruta y no empaquetados como ``loadLibrary``, los archivos deben ser de solo lectura con API 37.

7. Pendiente
------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Pendiente
     - Cómo cualificarlo
   * - Qué es un «estado válido del ciclo de vida» para el audio, y si ``mediaPlayback`` cumple la condición WIU
     - Página oficial «Background audio hardening» (``developer.android.com/about/versions/17/changes/bg-audio``), no consultada
   * - Tráfico al que afecta ``ACCESS_LOCAL_NETWORK`` (mDNS, multicast, servidores entrantes)
     - Documentación oficial del permiso de red local, no consultada
   * - Fecha en que Google Play exigirá API 37
     - Política de nivel de API objetivo de Google Play
   * - Compatibilidad de libvlc y medialibrary nativas
     - Revisar sus repositorios (código JNI, carga de bibliotecas)
   * - Comportamiento real
     - Compilar con ``targetSdk`` 37 y probar en Android 17
