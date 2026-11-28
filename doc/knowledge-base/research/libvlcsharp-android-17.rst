.. _knowledge-base-research-libvlcsharp-android-17:

===================================
LibVLCSharp en Android y Android 17
===================================

:Responsabilidad: identificar los flujos de LibVLCSharp en Android y contrastarlos con Android 17, con la evidencia de cada afirmación.
:Estado: análisis estático del 2026-11-26, cualificado el 2026-11-27 (instrucción ehangor 1.1.0, §8). No se compiló ni se ejecutó LibVLCSharp, y no se probó en ningún dispositivo: ninguna afirmación de este documento es un resultado de ejecución.
:Referencia: ``https://github.com/videolan/libvlcsharp``. Rama por defecto ``3.x`` en ``dca4f533f705cc6de60874f3976b6a7939ac8d55`` (2026-11-03) y rama ``master`` en ``52cb7c5b871752c6beeb3f32984a294a72cc52c8`` (2026-11-03). Licencia LGPL 2.1 (archivo ``LICENSE``). Solo se citan rutas y commits; no se copia código.
:Alcance de la inspección: el clon es completo (no superficial), pero eso no significa que se leyera entero. Los árboles tienen 698 (``3.x``) y 729 (``master``) archivos versionados, y las ramas, 1 299 y 1 410 commits alcanzables. Se leyeron solo los archivos y los commits que se citan; en el resto solo se buscaron patrones, con los resultados de las :doc:`búsquedas de ausencia </quality/experiments/android-17-absence-searches>`.
:Relación con ehangor: posible insumo para el horizonte H8 (reproducción integrada, objetivo por cualificar) y para H3 (Android) de la :doc:`hoja de ruta </product/product-roadmap>`. No es una decisión ni una selección de tecnología.

1. «Android 17» frente a «API 17»
---------------------------------

El término es ambiguo y el repositorio solo contiene uno de los dos sentidos:

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Sentido
     - Qué es
     - Presencia en el repositorio
   * - **Android 17**
     - Versión del sistema operativo, nivel de API 37 (documentación oficial de Android)
     - **Ninguna coincidencia.** En ninguno de los dos árboles aparecen «Android 17», «API 37», ``android37`` ni un ``targetSdkVersion`` 37, y ningún mensaje de commit los menciona (:ref:`búsquedas <quality-experiments-android-17-absence-searches-2-afirmaciones-y-resultados>`)
   * - **API 17**
     - Android 4.2 (Jelly Bean MR1)
     - Sí: commits de 2019 y 2020 sobre la carga de libvlc en API 17 y anteriores; ``minSdkVersion="17"`` en ``samples/LibVLCSharp.Android.Sample/Properties/AndroidManifest.xml`` y en el AAR ``org.videolan.libvlc.aar`` incluido

Este documento cubre los dos. Lo que se dice sobre Android 17 contrasta el código con la documentación oficial de Android; no es algo que el repositorio declare.

2. Plataforma Android declarada en el repositorio
-------------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - ``3.x``
     - ``master``
     - Evidencia
   * - Frameworks Android del núcleo
     - ``net9.0-android``, ``net10.0-android``; además ``monoandroid81`` (Xamarin), que solo se compila en Windows
     - Los mismos
     - ``src/LibVLCSharp/LibVLCSharp.csproj``
   * - Binding Java moderno
     - ``net9.0-android``, ``net10.0-android``; ``SupportedOSPlatformVersion`` 21
     - Igual
     - ``src/LibVLCSharp.Android.AWindowModern/LibVLCSharp.Android.AWindowModern.csproj``
   * - Binding Java heredado
     - ``monoandroid81``
     - Igual
     - ``src/LibVLCSharp.Android.AWindow/``
   * - AAR de libvlc incluido (los dos bindings usan el mismo archivo, SHA-256 ``fb48473d…c367c9``)
     - Su manifiesto: ``minSdkVersion`` 17, ``targetSdkVersion`` 28
     - Igual
     - ``Jars/org.videolan.libvlc.aar``
   * - Muestras MAUI y Uno
     - ``net9.0-android``; ``SupportedOSPlatformVersion`` 21 en MAUI
     - Igual
     - ``samples/…/*.csproj``
   * - Binarios nativos de libvlc
     - No están en el repositorio: vienen del paquete NuGet ``VideoLAN.LibVLC.Android`` (mensaje de error de ``Core.Android.cs``)
     - Igual
     - —

**Nivel de API objetivo.** Ningún proyecto de ``src/`` fija ``targetSdkVersion``, así que el nivel objetivo lo decide la aplicación que use la librería. Los valores por defecto de los frameworks (API 35 para ``net9.0-android`` según la documentación de Microsoft y API 36 para ``net10.0-android`` según una fuente no oficial) se consultaron en la web el 2026-11-26 y sus direcciones no se conservaron. Se tratan como declaraciones externas no verificadas.

**Diferencias entre ramas.** El código Android es funcionalmente igual: ``master`` cambia el espacio de nombres (``LibVLCSharp`` en lugar de ``LibVLCSharp.Platforms.Android``) y el formato, y mueve ``Core.Android.cs`` de ``Shared/Core/`` a ``Core/``.

3. Flujos de LibVLCSharp en Android
-----------------------------------

Actor principal: la **aplicación integradora** (la app .NET que usa LibVLCSharp). Actores secundarios: el **sistema Android**, la **libvlc nativa** y, en el descubrimiento, los **dispositivos de la red local**.

Según la instrucción ehangor 1.0.0, §30, la investigación de aplicaciones externas es una fuente de descubrimiento y no se crean UC por componente técnico. Por eso los flujos siguientes **no reciben identificadores de UC**: se describen por su nombre y se vinculan con artefactos existentes de ehangor. ehangor no tiene un UC de reproducción; la reproducción integrada es el horizonte H8, un objetivo por cualificar.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Flujo
     - Fuente principal (``3.x``)
     - Vínculo con ehangor
   * - Inicializar LibVLC en Android
     - ``src/LibVLCSharp/Shared/Core/Core.Android.cs``
     - :doc:`UC-27 </requirements/use-cases/uc-27-manage-media-dependencies>` y :doc:`SUP-C13 </requirements/supplementary-specification>`, solo como patrón de carga nativa
   * - Crear la instancia de LibVLC con las opciones por defecto de Android
     - ``src/LibVLCSharp/Shared/LibVLC.cs``
     - Sin UC. H8 (reproducción integrada)
   * - Mostrar el video en una vista de Android
     - ``src/LibVLCSharp/Platforms/Android/VideoView.cs``, ``LayoutChangeListener.cs``; AAR (``AWindow``)
     - Sin UC. H8 (reproducción integrada)
   * - Cambiar o liberar el reproductor de la vista
     - ``VideoView.cs`` (``Detach``, ``Dispose``)
     - Sin UC. H8 (reproducción integrada)
   * - Decodificar por hardware
     - ``src/LibVLCSharp/Shared/MediaConfiguration.cs``
     - Sin UC. H8 (reproducción integrada)
   * - Recibir los logs de libvlc
     - ``src/LibVLCSharp/Shared/Helpers/MarshalUtils.cs``
     - Sin UC. H8 (reproducción integrada)
   * - Descubrir renderers (Chromecast) y medios de la red local
     - ``src/LibVLCSharp/Shared/RendererDiscoverer.cs``, ``MediaDiscoverer.cs``
     - Sin UC ni horizonte que lo cubra
   * - Controlar la presentación: orientación, interfaz del sistema y pantalla encendida
     - ``src/LibVLCSharp.Forms/Platforms/Android/`` (``OrientationHandler``, ``SystemUI``, ``PowerManager``, ``Platform``)
     - Sin UC. H8 (reproducción integrada)
   * - Reproducir audio, también en segundo plano
     - Sin código Android propio: la salida de audio es de la libvlc nativa
     - Sin UC. H8 (segundo plano)

Inicializar LibVLC en Android
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Flujo básico**

1. La aplicación llama a ``Core.Initialize()``. En Android, el parámetro ``libvlcDirectoryPath`` no se usa.
2. El sistema carga ``libc++_shared`` con ``Java.Lang.JavaSystem.LoadLibrary("c++_shared")``, es decir, ``System.loadLibrary``.
3. El sistema llama a ``JNI_OnLoad`` de libvlc (P/Invoke) con el puntero de la máquina virtual de Java.
4. El sistema comprueba que las versiones mayores de LibVLC y LibVLCSharp coinciden (``EnsureVersionsMatch``) y marca la librería como cargada.

**Excepciones**

- **E1.** ``libc++_shared`` no se carga (``UnsatisfiedLinkError``): ``VLCException`` con la indicación de instalar ``VideoLAN.LibVLC.Android``.
- **E2.** ``JNI_OnLoad`` devuelve -1: ``VLCException``.
- **E3.** Las versiones mayores no coinciden: ``VLCException``.

**Historia relacionada con API 17**

- ``e7ab9ba`` (2019-12-31), «Fix LibVLC loading on Android API 17 and older»: cargaba ``libc++_shared`` solo si ``SdkInt <= JellyBeanMr1`` (API 17).
- ``be285a5`` (2020-01-27): la carga pasa a ser siempre, sin depender de la versión de Android.
- Desde entonces no hay ninguna comprobación de la versión de Android en ``src/``: 0 coincidencias de ``SdkInt``, ``BuildVersionCodes`` y ``Build.VERSION`` en los 262 y 281 archivos de ``src/`` de las dos ramas (:ref:`búsquedas <quality-experiments-android-17-absence-searches-2-afirmaciones-y-resultados>`).

Crear la instancia de LibVLC
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Flujo básico**

1. La aplicación crea ``LibVLC`` con o sin opciones.
2. Con las opciones por defecto activas, el sistema añade en Android ``--audio-resampler=soxr``.
3. libvlc crea la instancia.

**Alternativo**

- **A1.** Con el modo de depuración, el sistema añade ``--verbose=2``.

Mostrar el video en una vista
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Flujo básico**

1. La aplicación crea ``VideoView``, que hereda de ``SurfaceView``.
2. La aplicación asigna un ``MediaPlayer`` a la vista.
3. El sistema crea un ``AWindow`` (clase Java del AAR), registra la vista como receptora de los avisos de superficie, asocia la vista y llama a ``AttachViews()``.
4. El sistema entrega el ``AWindow`` a libvlc con ``libvlc_media_player_set_android_context``.
5. El sistema registra un ``LayoutChangeListener``: cada cambio de tamaño de la vista se comunica con ``AWindow.SetWindowSize(ancho, alto)``.
6. libvlc dibuja en la superficie. Las subclases pueden atender ``OnSurfacesCreated`` y ``OnSurfacesDestroyed``.

**Alternativos**

- **A1.** La aplicación fuerza el tamaño con ``TriggerLayoutChangeListener()``.
- **A2.** Con MAUI o Uno, el handler o renderer de la plataforma crea y aloja la misma ``VideoView`` (``src/LibVLCSharp.MAUI/Handlers/``, ``src/LibVLCSharp.Uno/VideoView.Android.cs``).

Cambiar o liberar el reproductor de la vista
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Flujo básico**

1. La aplicación asigna otro ``MediaPlayer``, o ``null``.
2. El sistema desasocia el anterior: quita los avisos, ``DetachViews()``, elimina el listener y libera el ``AWindow``.
3. Si hay un reproductor nuevo, continúa como «Mostrar el video en una vista» desde el paso 3.

**Alternativo**

- **A1.** La vista se libera (``Dispose(true)``): el sistema desasocia el reproductor **antes** de liberar la vista base. El orden se corrigió en ``b9d0a1b`` (2026-07-01, «Android: fix video view disposal»), que antes desasociaba después de ``base.Dispose`` y también durante la finalización.

Decodificar por hardware
~~~~~~~~~~~~~~~~~~~~~~~~

**Flujo básico**

1. La aplicación activa ``EnableHardwareDecoding`` en ``MediaConfiguration``.
2. En Android, el sistema añade la opción del medio ``:codec=mediacodec_ndk``.

**Alternativo**

- **A1.** Desactivado: no se añade ninguna opción, de modo que libvlc decide.

Recibir los logs de libvlc
~~~~~~~~~~~~~~~~~~~~~~~~~~

**Flujo básico**

1. La aplicación se suscribe al evento de log.
2. libvlc entrega el formato y la lista de argumentos (``va_list``).
3. El sistema formatea el mensaje con ``vsnprintf`` de la biblioteca C de Linux y lo entrega.

**Alternativo**

- **A1.** En Android x86_64, el sistema copia la ``va_list`` antes de cada llamada de formato, porque en esa arquitectura es una estructura mutable. Lo corrigió ``122be5f`` (2026-09-23).

Descubrir renderers y medios de la red local
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Flujo básico**

1. La aplicación crea ``RendererDiscoverer`` sin nombre: en Android se usa ``microdns_renderer`` (mDNS).
2. La aplicación inicia el descubrimiento.
3. El sistema notifica cada renderer encontrado o perdido (``ItemAdded``, ``ItemDeleted``).

**Alternativo**

- **A1.** ``MediaDiscoverer`` descubre medios con los servicios de libvlc que la aplicación elija.

**Evidencia:** según el comentario de ``src/LibVLCSharp.Tests/RendererDiscovererTests.cs``, su prueba necesita un Chromecast en la misma red local. Las muestras MAUI piden ``INTERNET`` y ``ACCESS_NETWORK_STATE``, y ningún archivo del repositorio pide ``ACCESS_LOCAL_NETWORK``.

Controlar la presentación (Xamarin.Forms)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Flujo básico**

1. La aplicación inicializa ``Platform.Init(activity)``, que sigue la actividad actual con los avisos del ciclo de vida.
2. Para bloquear la orientación, el sistema calcula la actual a partir de la rotación y de ``DisplayMetrics`` y la fija con ``Activity.RequestedOrientation``.
3. Para la pantalla completa, el sistema cambia ``SystemUiVisibility`` con las banderas inmersivas.
4. Para mantener la pantalla encendida, el sistema añade o quita ``KeepScreenOn`` en la ventana.

**Alternativos**

- **A1.** Al desbloquear la orientación, el sistema fija ``ScreenOrientation.User``.
- **A2.** Si no hay actividad o la pantalla no está disponible, la operación no hace nada.

Reproducir audio
~~~~~~~~~~~~~~~~

El repositorio no contiene código Android de audio: ni foco de audio, ni ``MediaSession``, ni servicio en primer plano. La búsqueda de ``AudioFocus``, ``AudioManager``, ``ForegroundService``, ``StartForeground``, ``MediaSession``, ``WAKE_LOCK`` y ``ACCESS_LOCAL_NETWORK`` da una sola coincidencia por rama: el permiso ``WAKE_LOCK`` del manifiesto de la muestra Forms MediaElement. En ``src/`` no hay ninguna. La versión anterior de este documento decía que la búsqueda no devolvía nada; se corrigió con la :ref:`búsqueda reproducible <quality-experiments-android-17-absence-searches-2-afirmaciones-y-resultados>`. La salida de audio la hace la libvlc nativa, cuyo código no está en este repositorio. La reproducción en segundo plano es responsabilidad de la aplicación.

4. Contraste con Android 17 (API 37)
------------------------------------

Fuente de los cambios: la documentación oficial de Android, en sus páginas «Behavior changes: all apps» y «Behavior changes: Apps targeting Android 17 or higher», consultadas el 2026-11-26. Los estados de la última columna son:

- **No tratado:** el repositorio no tiene código para el cambio.
- **Sin impacto en el código analizado:** el código no usa lo que el cambio afecta.
- **Indeterminado:** depende de algo que no está en el repositorio o que la documentación no precisa.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Cambio de Android 17
     - A quién aplica
     - Flujos afectados
     - Evidencia en LibVLCSharp
     - Estado
   * - **Audio en segundo plano**: reproducción, foco de audio y volumen fuera de un estado válido del ciclo de vida. La reproducción y el volumen fallan en silencio y el foco devuelve ``AUDIOFOCUS_REQUEST_FAILED``. Con API 37 hace falta un servicio en primer plano con capacidad *while-in-use*
     - Todas las apps; más estricto con API 37
     - audio
     - Sin código de audio ni de servicio (§3, «Reproducir audio»)
     - **No tratado.** La aplicación integradora debe gestionarlo; el efecto sobre la salida nativa de libvlc no se comprobó
   * - **Carga dinámica segura de bibliotecas nativas**: todo archivo nativo cargado con ``System.load()`` debe ser de solo lectura, o se lanza ``UnsatisfiedLinkError``
     - Apps con API 37
     - inicialización
     - Usa ``System.loadLibrary("c++_shared")`` y P/Invoke a ``libvlc``, no ``System.load()``
     - **Indeterminado:** la documentación no precisa ``System.loadLibrary`` ni ``dlopen``
   * - **Permiso de red local** ``ACCESS_LOCAL_NETWORK`` (grupo ``NEARBY_DEVICES``) para descubrir dispositivos de la red local, incluidos receptores de *casting*
     - Obligatorio con API 37
     - descubrimiento en la red local
     - Descubrimiento por mDNS (``microdns_renderer``); las muestras no piden el permiso
     - **No tratado.** Con API 37 la aplicación tendría que pedirlo o usar un selector del sistema; los tipos de tráfico afectados (mDNS, SSDP) no los detalla la documentación
   * - **Restricciones de orientación en pantallas grandes** (sw ≥ 600 dp): con API 37 desaparece la excepción voluntaria y se ignoran orientación, redimensionado y relación de aspecto
     - Apps con API 37
     - presentación
     - ``OrientationHandler`` fija ``RequestedOrientation``
     - **No tratado:** en esas pantallas el bloqueo de orientación no tendría efecto con API 37
   * - **Límites de memoria** según la RAM del dispositivo
     - Todas las apps
     - vista de video, decodificación por hardware
     - Sin código de memoria en la librería; el consumo lo determina libvlc nativa
     - **Indeterminado**
   * - ``static final`` **inmutables**: no se pueden modificar por reflexión (``IllegalAccessException``) ni por JNI (cierre de la app)
     - Apps con API 37
     - inicialización, vista de video
     - En el AAR, las únicas ``static final`` son las de ``AndroidUtil`` (comprobaciones de versión hasta API 28), que la propia clase inicializa. En el pool de constantes de sus 13 clases no aparecen ``getDeclaredField``, ``setAccessible`` ni ``java/lang/reflect`` (comprobado de nuevo el 2026-11-27 sobre ``classes.jar``). El JNI nativo de libvlc no está en el repositorio
     - **Sin impacto en el código analizado**; la libvlc nativa queda **indeterminada**
   * - ``MessageQueue`` **sin bloqueos**: puede romper código que accede por reflexión a sus campos privados
     - Apps con API 37
     - vista de video
     - ``AWindow`` usa ``Looper`` (``getMainLooper``, ``myLooper``); ``MessageQueue`` no aparece en el pool de constantes de ninguna de las 13 clases del AAR
     - **Sin impacto en el código analizado**
   * - **Tráfico en claro**: retirada planificada de ``usesCleartextTraffic``
     - Todas (futuro)
     - instancia de LibVLC
     - La red de libvlc es nativa; no se comprobó si respeta la configuración de seguridad de red de Android
     - **Indeterminado**
   * - **ECH** (cifrado del Client Hello) en TLS
     - Apps con API 37
     - —
     - Solo con HttpEngine, WebView u OkHttp, según la documentación; libvlc no usa ninguno en el código analizado
     - **Sin impacto en el código analizado**
   * - **Bucle local entre perfiles** bloqueado
     - Todas
     - —
     - Sin uso en el código analizado
     - **Sin impacto en el código analizado**

**Nivel de API objetivo.** Los cambios con la etiqueta «Apps con API 37» solo se aplican si la aplicación integradora declara API 37. Con los frameworks del repositorio (§2), el valor por defecto sería 35 o 36. Que exista un framework de .NET para Android con API 37 no se comprobó en este análisis.

.. _knowledge-base-research-libvlcsharp-android-17-5-clasificacion-del-conocimiento:

5. Clasificación del conocimiento
---------------------------------

Los tipos son los de la :ref:`metodología de investigación externa <knowledge-base-methodology-external-research-2-tipos-de-conocimiento>` (instrucción ehangor 1.1.0, §32).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Tipo
     - Qué contiene en este documento
   * - ``SOURCE``
     - El repositorio en los dos commits indicados; el AAR incluido (``Jars/org.videolan.libvlc.aar``); las páginas oficiales de cambios de Android 17 (consultadas el 2026-11-26)
   * - ``EVIDENCE``
     - Rutas y commits citados en §2 a §4; las :doc:`búsquedas de ausencia </quality/experiments/android-17-absence-searches>` con su salida completa y sus códigos
   * - ``OBSERVATION`` de código fuente
     - Los flujos de §3, leídos en ``Core.Android.cs``, ``VideoView.cs``, ``MediaPlayer.cs``, ``LibVLC.cs``, ``MediaConfiguration.cs``, ``MarshalUtils.cs``, ``RendererDiscoverer.cs`` y los servicios de Forms
   * - ``OBSERVATION`` de configuración
     - Frameworks, ``SupportedOSPlatformVersion``, manifiestos de las muestras y del AAR (§2)
   * - ``OBSERVATION`` histórica
     - Commits ``e7ab9ba``, ``be285a5``, ``b9d0a1b`` y ``122be5f`` (§3). Se leyeron esos commits, no toda la historia
   * - Documentación oficial
     - Los cambios de Android 17 de la primera columna de §4
   * - Afirmación de ausencia
     - Toda frase «no hay», «ninguna» o «sin código» de §1 a §4. Cada una remite a una búsqueda con población, patrón y código de salida
   * - ``INFERENCE``
     - Las conclusiones 2 y 3 de §6, y la columna «Estado» de §4 cuando dice «No tratado» o «Sin impacto en el código analizado»
   * - ``HYPOTHESIS``
     - Que el bloqueo de orientación no tenga efecto en pantallas grandes con API 37 (§4); que la carga con ``System.loadLibrary`` no esté afectada
   * - ``LIMITATION``
     - Análisis estático; código nativo de libvlc fuera del repositorio; valores por defecto de los frameworks no verificados (§2); búsquedas léxicas
   * - Compatibilidad no comprobada
     - Toda la de §4: ninguna fila declara compatibilidad ni incompatibilidad
   * - Correspondencia con requisitos existentes
     - Columna «Vínculo con ehangor» de §3: UC-27 y SUP-C13 como patrón; el resto, sin UC (H8)
   * - Aplicabilidad potencial (``DISCOVERY``)
     - Insumo para cualificar H8 y H3 si se decide hacerlo. No crea obligaciones del producto
   * - Decisión pendiente
     - Ninguna planteada por este documento. La selección de un motor de reproducción no se hace aquí (instrucción 1.1.0, §4)

6. Conclusiones respaldadas por la evidencia
--------------------------------------------

1. En el repositorio no hay código, documentación ni mensajes de commit sobre Android 17 (búsquedas con 0 coincidencias). Lo que menciona es API 17 (Android 4.2), a propósito de la carga de libvlc (2019–2020). Hoy esa carga ya no depende de la versión.
2. Las responsabilidades que Android 17 endurece (audio en segundo plano, red local, orientación en pantallas grandes) están en la aplicación integradora, no en LibVLCSharp: la librería no tiene código para ellas.
3. La compatibilidad de la libvlc nativa con Android 17 (memoria, JNI, red, carga de bibliotecas) no se puede determinar desde este repositorio: depende del paquete ``VideoLAN.LibVLC.Android``.

7. Pendiente
------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Pendiente
     - Cómo cualificarlo
   * - Comportamiento real en Android 17
     - Compilar una muestra con API 37 y ejecutarla en un dispositivo o emulador con Android 17
   * - Compatibilidad de la libvlc nativa
     - Analizar el paquete ``VideoLAN.LibVLC.Android`` (versión, alineación de páginas, carga) y el código de vlc-android
   * - ``System.loadLibrary`` frente a la carga dinámica segura
     - Consultar las notas de versión de Android 17 o probarlo
   * - Issues del proyecto sobre Android 17
     - El seguimiento está en ``code.videolan.org`` (lo citan los commits); no se consultó
