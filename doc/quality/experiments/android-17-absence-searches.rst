.. _quality-experiments-android-17-absence-searches:

=============================================================
Búsquedas de ausencia de las investigaciones sobre Android 17
=============================================================

:Responsabilidad: respaldar las afirmaciones de ausencia de :doc:`LibVLCSharp en Android y Android 17 </knowledge-base/research/libvlcsharp-android-17>` y de :doc:`vlc-android y Android 17 </knowledge-base/research/vlc-android-android-17>` con una búsqueda reproducible, sin truncar y con su código de salida.
:Script: ``tools/research/android_17_absence_searches.sh`` (instrumento de investigación, no código de producción).
:Resultados en bruto: :download:`android-17-absence-searches.txt <android-17-absence-searches.txt>`. Se ejecutó dos veces con salida idéntica el 2026-11-27.
:Procedimiento aplicado: el de las :ref:`afirmaciones de ausencia <knowledge-base-methodology-external-research-5-afirmaciones-de-ausencia>`.

1. Instrumento
--------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Valor
   * - Uso
     - ``sh tools/research/android_17_absence_searches.sh <clon-de-libvlcsharp> <clon-de-vlc-android>``
   * - Método
     - ``git grep -n -I -E -i`` sobre el árbol de un commit fijo, no sobre el directorio de trabajo. Los mensajes de commit se buscan con ``git log -i -E --grep``
   * - Población
     - Archivos versionados del commit dentro del alcance (``git ls-tree -r``). Para los commits, los alcanzables desde el commit; solo se buscan sus mensajes, no sus cambios
   * - Exclusiones
     - Archivos binarios (``-I``). Fuera del alcance indicado en cada búsqueda
   * - Códigos de salida
     - 0: hay coincidencias. 1: ninguna coincidencia en la población. Mayor que 1: fallo del instrumento, sin veredicto
   * - Límite común
     - Una búsqueda léxica solo prueba la ausencia del patrón buscado, no la del comportamiento. No examina binarios, dependencias Maven o NuGet, ni código nativo que no esté en el repositorio

.. _quality-experiments-android-17-absence-searches-2-afirmaciones-y-resultados:

2. Afirmaciones y resultados
----------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Afirmación
     - Repositorio y commit
     - Alcance
     - Población (archivos)
     - Patrón (resumen)
     - Coincidencias
     - Código
     - Veredicto y alcance
   * - No hay referencias a Android 17 ni a API 37
     - LibVLCSharp ``dca4f53`` (``3.x``)
     - Todo el árbol
     - 698
     - ``android 17``, ``api (level) 37``, ``android37``, ``targetSdkVersion 37``
     - 0
     - 1
     - Ausencia del patrón en el árbol de ``3.x``
   * - Ídem
     - LibVLCSharp ``52cb7c5`` (``master``)
     - Todo el árbol
     - 729
     - Ídem
     - 0
     - 1
     - Ídem en ``master``
   * - No hay comprobaciones de versión de Android
     - LibVLCSharp, las dos ramas
     - ``src/``
     - 262 y 281
     - ``SdkInt``, ``BuildVersionCodes``, ``Build.VERSION``
     - 0 y 0
     - 1 y 1
     - Ausencia en ``src/``. No cubre las muestras ni el AAR
   * - No hay código de audio, servicio en primer plano ni red local
     - LibVLCSharp, las dos ramas
     - Todo el árbol
     - 698 y 729
     - ``AudioFocus``, ``AudioManager``, ``ForegroundService``, ``StartForeground``, ``MediaSession``, ``WAKE_LOCK``, ``ACCESS_LOCAL_NETWORK``
     - 1 y 1
     - 0 y 0
     - **Corrige el documento anterior.** La coincidencia es el permiso ``WAKE_LOCK`` del manifiesto de la muestra Forms MediaElement. En ``src/`` no hay ninguna
   * - Ningún commit menciona Android 17 ni API 37
     - LibVLCSharp, las dos ramas
     - Mensajes
     - 1 299 y 1 410 commits alcanzables
     - ``android 17``, ``api 37``
     - 0 y 0
     - —
     - Solo mensajes; los cambios no se inspeccionaron uno por uno
   * - No hay referencias a Android 17 ni a API 37
     - vlc-android ``17fbcc9``
     - Todo el árbol
     - 2 602
     - ``(target|compile)Sdk … 37``, ``android 17``, ``api (level) 37``
     - 0
     - 1
     - Ausencia del patrón
   * - No hay comprobaciones de versión por encima de API 34
     - vlc-android
     - ``application/``, ``medialibrary/``
     - 2 487
     - ``SDK_INT`` contra 35 a 39; ``VANILLA_ICE_CREAM``, ``BAKLAVA``, ``CINNAMON``
     - 0
     - 1
     - Ausencia en esas formas. Una comparación escrita de otra manera no se detecta
   * - No usa ``System.load(``
     - vlc-android
     - Ídem
     - 2 487
     - ``System\.load\(``
     - 0
     - 1
     - Ausencia en el código Kotlin y Java del repositorio
   * - No usa reflexión de campos
     - vlc-android
     - Ídem
     - 2 487
     - ``getDeclaredField``, ``setAccessible``
     - 0
     - 1
     - Ídem
   * - No accede a ``android.os.MessageQueue``
     - vlc-android
     - Ídem
     - 2 487
     - ``MessageQueue`` (sin distinguir mayúsculas)
     - 5
     - 0
     - **Corrige el documento anterior**, que decía «sin referencias». Las 5 líneas son una propiedad propia ``messageQueue`` (una ``LinkedBlockingQueue``) del servidor de acceso remoto, no ``android.os.MessageQueue``
   * - No usa los modos de lanzamiento desde segundo plano
     - vlc-android
     - Ídem
     - 2 487
     - ``BACKGROUND_ACTIVITY_START``, ``BackgroundActivityStartMode``
     - 0
     - 1
     - Ausencia del patrón
   * - No declara la exclusión de pantallas grandes
     - vlc-android
     - ``application/``
     - 2 355
     - ``PROPERTY_COMPAT``, ``ALLOW_RESTRICTED_RESIZABILITY``
     - 0
     - 1
     - Ausencia de esas propiedades
   * - No pide el permiso de red local
     - vlc-android
     - Todo el árbol
     - 2 602
     - ``ACCESS_LOCAL_NETWORK``, ``NEARBY_WIFI_DEVICES``, ``NEARBY_DEVICES``
     - 0
     - 1
     - Ausencia en el repositorio
   * - No tiene configuración de seguridad de red
     - vlc-android
     - ``application/``
     - 2 355
     - ``networkSecurityConfig``, ``domainEncryption``
     - 0
     - 1
     - Ausencia del patrón
   * - El único commit que nombra «Android 17» trata de API 17
     - vlc-android
     - Mensajes
     - 18 448 commits alcanzables
     - ``android 17``, ``api 37``
     - 1 (``afc6b8df9``)
     - —
     - Solo mensajes; el cambio de ese commit sí se inspeccionó

3. Correcciones derivadas
-------------------------

Las dos coincidencias inesperadas corrigen afirmaciones anteriores de los documentos de investigación. Ambos documentos se actualizaron para citar esta evidencia. Las búsquedas de la primera versión de los documentos se hicieron con filtros de presentación (``head``) y sin conservar el código de salida, de modo que no podían respaldar una ausencia. Es el defecto que registra la lección L-026 de ``kaupamex-docs`` (:ref:`modelo de verificación, §6 <quality-verification-model-6-lecciones-aprendidas-y-controles>`); se registra como hallazgo H-13.
