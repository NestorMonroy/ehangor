.. _knowledge-base-research-multiplatform-organization-analysis:

=========================================================
Organización multiplataforma, construcción y distribución
=========================================================

:Responsabilidad: preservar la investigación de cómo organizan, integran, construyen y distribuyen aplicaciones multiplataforma las referencias externas (Electron Cash como referencia prioritaria), qué significa la decisión aprobada del motor único y qué alternativas y restricciones de construcción, empaquetado y distribución existen por plataforma, con la evidencia y la disposición de cada hallazgo para ehangor. No diseña la arquitectura técnica de ehangor, no selecciona tecnologías, no crea repositorios y no modifica decisiones aprobadas.
:Estado: investigación del 2026-11-29 (instrucción ehangor 1.4.1, Partes IX y X, §49 a §60). Análisis estático de código y configuración más documentación oficial primaria. No se compiló, instaló ni ejecutó ninguna referencia, ni se usó ningún dispositivo Android, iOS, Windows o macOS: ninguna afirmación de este documento es un resultado de ejecución.
:Fuentes: referencias del §2 (repositorio, commit completo y profundidad); documentación oficial citada en cada tabla; investigación previa recuperada: :doc:`análisis de requisitos </requirements/requirements-analysis>` (§16.8, Electrum, Electron Cash y Chaquopy), :doc:`diseño, Parte 3 </architecture/03-target-architecture-and-evolution>` (§18.9, plataformas móviles), :doc:`inventario de referencias </knowledge-base/research/reference-inventory>`, :doc:`vlc-android y Android 17 </knowledge-base/research/vlc-android-android-17>` y :doc:`LibVLCSharp en Android y Android 17 </knowledge-base/research/libvlcsharp-android-17>`.
:Autoridades afectadas: :doc:`ADR-0032 </architecture/decisions/adr-0032-reusable-engine-and-platform-capabilities>` (solo interpretación, sin revocación), :doc:`ADR-0004 </architecture/decisions/adr-0004-windows-x64-target-platform>`, :doc:`ADR-0039 </architecture/decisions/adr-0039-ffmpeg-build-in-user-data-directory>`, :doc:`lista de riesgos </project-management/risk-list>` (R-32 a R-37), :doc:`especificación suplementaria </requirements/supplementary-specification>` (SUP-C06, SUP-C09, SUP-C12, SUP-C13), :doc:`necesidades </business/stakeholders-and-needs>` (NEED-03, NEED-07, NEED-08, NEED-10, NEED-12) y :doc:`capacidades </analysis/capabilities>` (C09, C13, C15, C16). Ninguna se modifica aquí: las propuestas están en el §14.

1. Propósito y relación con otros documentos
--------------------------------------------

**Por qué es un documento especializado (§132).** La investigación de organización multiplataforma y de cadenas de construcción no cabe en el inventario de referencias (identidad y disposición) ni en el análisis de requisitos (necesidades y requisitos), y su contenido no es una decisión de arquitectura. Su población son las referencias que muestran cómo un mismo producto llega a varias plataformas; su responsabilidad, preservar la evidencia y las alternativas para decisiones posteriores; su mantenimiento, ampliarlo cuando se investigue otra referencia o cambie una cadena de construcción citada.

**Lo que no cubre.** El catálogo de runtimes y modelos, la matriz Modelo–Runtime y la viabilidad completa Runtime–Plataforma corresponden a la investigación de inferencia de esta misma ejecución; aquí solo se registra la parte de integración nativa y empaquetado (§9.6). La reproducción multimedia y FFmpeg corresponden a la investigación multimedia; aquí solo se registra el ciclo de distribución de los artefactos (§10).

**Clasificación de evidencia (§21)** usada en las tablas: *declaración* (afirmación del proyecto de referencia, por ejemplo un README), *documental* (documentación oficial primaria), *código* (ruta y línea leídas), *prueba no ejecutada* (existe, no se ejecutó), *inferencia* (deducción del investigador, marcada como tal), *aplicabilidad* (evaluación para ehangor), *propuesta* (candidata, no aprobada) y *decisión* (aprobada en ehangor).

2. Referencias investigadas
---------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Referencia
     - Origen y ubicación
     - Revisión y profundidad
     - Licencia
     - Uso en este documento
   * - Electron Cash
     - ``https://github.com/Electron-Cash/Electron-Cash``; ``/tmp/Electron-Cash``
     - ``master`` en ``eb43136013ee6eec5613563c682b40795ede608e`` (2026-11-18, versión ``4.4.6``); clon completo, 12 840 commits, árbol limpio. El historial completo hizo innecesaria la copia en ``/tmp/ref141``
     - MIT (``LICENCE``); ``ios/`` tiene ``LICENCE`` y ``LICENSE`` propios
     - Referencia prioritaria (§3)
   * - Electrum
     - ``https://github.com/spesmilo/electrum``; ``/tmp/electrum``
     - ``fa102a2501a9db6442330348d75c88586a94fb21`` (2026-11-26); clon completo
     - MIT
     - Contraste de la cadena Android (§4)
   * - Chaquopy (documentación)
     - ``https://github.com/chaquo/chaquopy``; ``/tmp/ref141/chaquopy``
     - ``be3fa4825a864df3fd09c289f3a10974efa2aa1c`` (2026-11-27); ``--depth 1``, ``--filter=blob:none``, solo ``product/runtime/docs/sphinx``
     - MIT
     - Documentación primaria de la integración Python en Android
   * - Briefcase (documentación)
     - ``https://github.com/beeware/briefcase``; ``/tmp/ref141/briefcase``
     - ``bcaa5fd6c22ca02b4cb50762784fe571a7a93367`` (2026-11-25); superficial y disperso, solo ``docs/en``
     - BSD-3-Clause
     - Cadena vigente de BeeWare para iOS y Android
   * - CPython (documentación)
     - ``https://github.com/python/cpython``; ``/tmp/ref141/cpython-docs``
     - ``6e8fc180ab27d2d5eec54e2e84a019771e1dcff5`` (2026-11-29); superficial y disperso: ``Doc/using/ios.rst``, ``Doc/using/android.rst``, ``Doc/library/intro.rst``
     - PSF
     - Restricciones oficiales de Python en iOS y Android
   * - VoiceBlueprintPro
     - ``https://github.com/DevTunaSoft/VoiceBlueprintPro``; ``/tmp/VoiceBlueprintPro``
     - ``e9a2a637d8710dfa7106c988c50be9525ce6d768``; clon completo. Solo estructura de plataformas
     - AGPL-3.0 (``LICENSE``); componentes nativos con licencias propias (17 avisos, incluido GPL-3.0 de eSpeak NG)
     - Comparación de estrategias (§7)
   * - vlc-android y LibVLCSharp
     - ``/tmp/vlc-android`` y ``/tmp/libvlcsharp``
     - ``17fbcc953672310797009931f5945fe4dfaf8c2c`` y ``dca4f533f705cc6de60874f3976b6a7939ac8d55``; clones completos (investigación previa)
     - GPL-2.0 y LGPL-2.1
     - Comparación (biblioteca nativa común con integraciones por plataforma)
   * - VLC y vlc-ios
     - ``/tmp/ref141/vlc`` y ``/tmp/ref141/vlc-ios``, adquiridos por otro agente de esta ejecución
     - ``a75e766d82c461f3f5e8be7e91a8a2aaabc200c1`` (superficial) y ``f5be42843fee6a8c8e31b78be40c3261b3d75c9f``
     - GPL-2.0 (``COPYING``) y LGPL-2.1 (``COPYING.LIB``) en VLC; GPL-2.0 o posterior y MPL-2.0 en vlc-ios (``COPYING``)
     - Organización multirrepositorio
   * - PocketPal AI, Google AI Edge Gallery, MNN, Open Edge AI
     - ``/tmp/ref141/{pocketpal-ai,google-ai-edge-gallery,MNN,open-edge-ai-core-app}``, adquiridos por otros agentes (no se clonaron aquí)
     - ``25b1c1c495c8a280e5579b4ddd670c2587ddbea2``, ``e4624ebf590d9b20da531f4f60b0a03f03609321``, ``73d5297bc3cfa9ad274488aec25e6cb1acc7d474``, ``345a9218f306a1aa9fdcb446fd4c98e258182a98``; todos superficiales
     - MIT, Apache-2.0, Apache-2.0, MIT
     - Solo estructura e integración nativa (§7, §9.6)

3. Electron Cash: investigación diferencial
-------------------------------------------

3.1 Qué estaba respondido y qué se amplía
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La investigación previa (:doc:`análisis de requisitos </requirements/requirements-analysis>`, §16.8, sobre el mismo commit ``eb4313601``) estableció: Android con Chaquopy, ``minSdkVersion 24``, ABI ``arm64-v8a`` y ``x86_64``, Kotlin que llama en proceso a ``AndroidCommands`` con retrollamadas en LiveData; iOS con Briefcase 0.2.6, rubicon-objc y Python 3.6; complementos externos en zip verificados con SHA-256; y la consecuencia aceptada de que el pool de procesos de escritorio no se impone a Android. Esa evidencia **sigue siendo aplicable** al commit inspeccionado.

Se amplía en: comportamiento real de cada directorio; versiones fijadas de la cadena Android y su vigencia frente al historial de Chaquopy; ciclo de vida del proceso en Android; condicionales de plataforma dentro del núcleo; vigencia de la cadena iOS frente a la cadena actual de BeeWare y CPython; escritorio, distribución y pruebas; y separación entre lo específico de Electron Cash y lo generalizable.

**Corrección a la investigación previa.** El §16.8 cita «Chaquopy 17.2» como documentación consultada; el plugin que Electron Cash fija es ``com.chaquo.python:gradle:17.0.0`` (``android/build.gradle``, línea 13). Las dos afirmaciones son compatibles (una describe la documentación vigente, la otra la versión usada), pero no deben leerse como la misma versión. Disposición: EXTENDS_EXISTING sobre el §16.8.

3.2 Componentes y comportamiento observado
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Directorio
     - Comportamiento observado
     - Evidencia
     - Clase
   * - ``electroncash/`` (131 archivos)
     - Núcleo funcional en Python compartido por todas las interfaces: cartera, red, demonio, almacenamiento, comandos, complementos. **Contiene condicionales de plataforma:** directorio de datos en Android (``util.py``, líneas 388 y 484, variable ``ANDROID_DATA``); carga de ``libsecp256k1`` distinta por plataforma (``secp256k1.py``, líneas 36 a 56: ``.dylib`` en macOS, ``.dll`` en Windows, a través de ``coincurve`` en Android, el propio ejecutable en iOS porque la biblioteca se enlaza en el binario, ``.so`` en Linux); binario de Tor integrado o del sistema (``tor/controller.py``, líneas 207 a 222)
     - Rutas citadas
     - Código
   * - ``electroncash_gui/``
     - Interfaces de escritorio y terminal: ``qt/``, ``text.py``, ``stdio.py``. La interfaz se carga por nombre: ``daemon.py``, líneas 351 a 367, ``__import__('electroncash_gui.' + gui_name)``. Las interfaces Android e iOS **no están aquí**: viven en ``android/app/src/main/python/electroncash_gui/android/`` y en ``ios/ElectronCash/electroncash_gui/ios_native/``, y se añaden al mismo espacio de nombres al empaquetar
     - ``daemon.py``; árbol de directorios
     - Código
   * - ``electroncash_plugins/``
     - Complementos internos con ``available_for`` por interfaz (``plugins.py``, líneas 93 y 94; carga de ``electroncash_plugins.<nombre>.<interfaz>``, líneas 222 a 240). Solo ``fusion`` declara ``android`` (``fusion/__init__.py``, línea 38) y tiene ``fusion/android.py``; los de hardware son ``qt`` y ``cmdline``. ``fusion/compatibility.py``, línea 44, omite en Android la exigencia de ``libsecp256k1`` rápida
     - Rutas citadas
     - Código
   * - ``android/``
     - Aplicación Kotlin con vistas XML y Data Binding, que embebe Python con Chaquopy y empaqueta del repositorio solo ``electroncash/``, ``electroncash_plugins/fusion/`` y ``electroncash_gui/android/`` (``app/build.gradle``, líneas 73 a 88). Construcción reproducible en Docker (``Dockerfile``, ``build.sh``) que produce un APK
     - §3.3 y §3.4
     - Código
   * - ``ios/``
     - Interfaz nativa UIKit escrita en Python sobre rubicon-objc (16 128 líneas en ``ios_native/``), código Objective-C auxiliar (``CustomCode/``) y un script que **genera** el proyecto Xcode con Briefcase 0.2.6 copiando ``../electroncash`` (``make_ios_project.sh``, línea 65)
     - §3.5
     - Código
   * - ``contrib/``
     - Construcción de escritorio y dependencias nativas: ``build-wine/`` (ejecutable de Windows con Wine, MinGW, PyInstaller y NSIS), ``osx/`` (aplicación y DMG), ``build-linux/`` (AppImage y distribución de fuentes), ``make_secp``, ``make_zbar``, ``make_tor``, ``make_openssl``; ``deterministic-build/`` con requisitos fijados por hash (incluido ``requirements-android.txt``); ``update_checker/releases.json`` firmado
     - §3.6
     - Código
   * - ``scripts/``
     - Utilidades de línea de órdenes que importan el núcleo para consultar la red (``peers``, ``servers``, ``get_history``…). No intervienen en la construcción ni en la distribución
     - ``scripts/peers``, líneas 1 a 14
     - Código
   * - ``.github/workflows/``
     - ``run-tox.yml``: pruebas del núcleo en macOS, Ubuntu y Windows con Python 3.8 a 3.14 (con exclusiones por sistema). ``build.yml``: construcción manual o semanal de AppImage, fuentes, Windows y Android (APK con almacén de claves ficticio); macOS solo manual; **iOS no se construye**. ``audit.yml``: ``pip-audit`` diario de los requisitos fijados
     - Archivos citados
     - Código

3.3 Integración Python–Kotlin en Android (§50, reconstrucción)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - Comportamiento
     - Evidencia (código)
   * - Punto de entrada
     - ``App.onCreate`` arranca el intérprete de forma perezosa con ``Python.start(AndroidPlatform(app))`` y obtiene módulos con ``py.getModule("electroncash.<n>")`` y ``"electroncash_gui.android.<n>"``
     - ``App.kt``, líneas 17 a 22 y 43 a 58
   * - Contrato entre lenguajes
     - No hay una API diseñada para Kotlin: Kotlin manipula objetos Python (``PyObject``) y llama atributos por nombre (``callAttr``). El contrato funcional es ``AndroidCommands``, subclase de ``electroncash.commands.Commands`` (el mismo registro de comandos de la CLI y JSON-RPC) con órdenes añadidas
     - ``Daemon.kt``, líneas 27 a 63; ``console.py``, líneas 81 a 104
   * - Flujo y concurrencia
     - Un solo proceso. El demonio y la red son hilos de Python; Kotlin vigila cada segundo que sigan vivos y lanza una excepción si se detienen. ``initialize`` baja ``sys.setswitchinterval`` a 0,001 s porque el GIL bloqueaba el hilo de interfaz (mediciones citadas en el comentario) y parchea ``threading`` para relanzar en el hilo principal las excepciones no tratadas
     - ``Daemon.kt``, líneas 47 a 63; ``daemon.py``, líneas 10 a 57
   * - Sucesos
     - El núcleo notifica por ``network.register_callback``; ``AndroidCommands`` reenvía el nombre del suceso a una función Kotlin, que publica en ``MutableLiveData``
     - ``console.py``, líneas 97 y 271 a 273; ``Daemon.kt``, líneas 65 a 71
   * - Persistencia
     - Escritura de la cartera en un ejecutor de un solo hilo para no bloquear la interfaz; ``AutoSaver`` guarda cada 300 s una cartera en sincronización larga «si el proceso es matado o el teléfono se apaga»
     - ``Daemon.kt``, líneas 123 a 146; ``console.py``, líneas 295 a 313
   * - Ciclo de vida del proceso
     - ``CaptionService``, servicio en primer plano de tipo ``dataSync``, mientras haya una cartera abierta, porque «hace que el sistema sea mucho menos propenso a matar el proceso»
     - ``AndroidManifest.xml``, líneas 47 a 50; ``Caption.kt``, líneas 30 a 47 y 85 a 111
   * - Procesos externos
     - Tor no se integra en Android: el README pide ejecutar antes una aplicación Tor aparte
     - ``android/README.md`` (declaración)
   * - Bibliotecas nativas
     - ``libsecp256k1`` llega en el wheel ``coincurve`` (``secp256k1.py``, línea 46). Las ruedas Android de ``coincurve`` 13.0.0 para ``cp313`` están **versionadas en Git** en ``android/wheels/`` y sus hashes se añaden en Gradle sin tocar el archivo determinista compartido; otras ruedas nativas proceden del repositorio de Chaquopy (``chaquopy-libffi``, ``chaquopy-secp256k1``, ``cryptography``)
     - ``app/build.gradle``, líneas 221 a 286; ``contrib/deterministic-build/requirements-android.txt``
   * - Cadenas y localización
     - ``generate_strings.py`` convierte a ``strings.xml`` las cadenas del escritorio, de Android **y de iOS**: el ``Dockerfile`` copia ``ios/ElectronCash/electroncash_gui/ios_native``, de modo que la construcción Android depende de archivos del árbol iOS
     - ``android/Dockerfile``; ``android/README.md``
   * - Cancelación y recuperación
     - No se identificó cancelación de operaciones entre Kotlin y Python más allá de cerrar la cartera o detener el demonio. La recuperación ante muerte del proceso descansa en el guardado periódico
     - Búsqueda en los archivos citados
   * - Pruebas
     - Las pruebas Android son las de ejemplo de la plantilla (40 líneas). El núcleo tiene 23 archivos de prueba en ``electroncash/tests`` (prueba no ejecutada)
     - ``android/app/src/test``, ``androidTest``

3.4 Cadena Android: versiones fijadas y vigencia
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Electron Cash (código)
     - Estado oficial (documental)
     - Valoración
   * - Plugin Chaquopy
     - ``17.0.0`` (``android/build.gradle``, línea 13), adoptado en ``a709ca2d2`` (2026-11-02, «Update android build for Python 3.13 with Chaquopy 17»)
     - 17.0.0 publicada el 2025-12-01; 17.1.0 el 2026-10-12 (Python 3.15, ``.so`` de solo lectura); 17.2.0 el 2026-10-26 (AGP 9.5) (``changelog.rst``)
     - **Vigente, no la última.** Inferencia: la elección de 17.0.0 un año después no se justifica en el commit
   * - Python en el dispositivo
     - ``version = "3.13"`` (``app/build.gradle``, línea 150)
     - 17.0 admite 3.10 a 3.14; para dispositivos de 16 KB «use Python 3.13 or later» (``changelog.rst``, 17.0.0)
     - Vigente
   * - Python de construcción
     - CPython 3.13.9 compilado en el ``Dockerfile``
     - Desde 17.0.0, ``buildPython`` debe tener la misma versión mayor y menor que la aplicación
     - Vigente. El README pide Python 3.8 en ``PATH``: **contradicción documental** con el ``Dockerfile``
   * - Instalación de dependencias
     - ``pip`` con ``--find-links ../wheels``; ruedas propias para ``coincurve``
     - Desde 17.0.0 ``pip`` usa ``--only-binary`` y ``--extra-index-url`` no admite rutas locales
     - Inferencia: las ruedas versionadas responden a esta restricción; el commit no lo declara
   * - SDK y herramientas
     - ``compileSdk`` y ``targetSdk`` 36, ``minSdk`` 24; AGP 8.9.1; Kotlin 2.1.0; JDK 17; ``build-tools`` 35.0.0
     - ``minSdk`` 24 exigido por Chaquopy (``android.rst``, líneas 52 a 60); target 36 exigido por Google Play desde el 2026-08-31 (SUP-C13)
     - Vigente
   * - ABI
     - ``arm64-v8a`` y ``x86_64``
     - ``armeabi-v7a`` y ``x86`` solo con Python 3.11 o anterior (``android.rst``, líneas 64 a 80)
     - Vigente
   * - Páginas de 16 KB
     - Sin declaración en el repositorio
     - Chaquopy 17 los admite, pero «many existing Android wheels will still fail to load on 16 KB devices»; Google Play: sin 16 KB no se publican actualizaciones desde el 2027-02-01 (página oficial de 16 KB)
     - **UNVERIFIED** para las ruedas de Electron Cash: no se comprobó su alineación
   * - Paquete
     - APK (``build.yml``; ``outputFileName`` en ``app/build.gradle``, línea 138)
     - Google Play exige AAB para aplicaciones nuevas desde agosto de 2021 (página oficial de App Bundle)
     - Que Electron Cash publique AAB en Google Play no se comprobó (UNVERIFIED)
   * - Servicio en primer plano
     - ``dataSync`` sin ``onTimeout`` (búsqueda de ausencia en ``android/app/src``)
     - Con target 35 o superior, ``dataSync`` y ``mediaProcessing`` tienen 6 h por cada 24 h; al vencer, ``onTimeout`` y ``stopSelf`` o excepción (página oficial de tiempos de espera)
     - Hallazgo: la configuración observada no trata el límite. No se verificó su efecto en ejecución

3.5 Cadena iOS: histórica, no vigente
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Electron Cash (código y declaración)
     - Cadena vigente (documental)
   * - Herramienta
     - Briefcase 0.2.6, ``cookiecutter`` 1.6.0, ``pip`` 18.0, ``setuptools`` 40.6.2, ``pbxproj`` 2.5.1; ``python3 setup.py ios`` (``ios/README.rst``; ``make_ios_project.sh``, línea 74)
     - Briefcase actual se configura en ``pyproject.toml`` y genera el proyecto Xcode; ``min_os_version`` por omisión 15.0; dispositivos físicos iOS o iPadOS 17 o posterior; «Briefcase can't produce a distributable iOS artefact»: la distribución se hace con Xcode (``docs/en/reference/platforms/iOS/xcode.md``)
   * - Python
     - 3.6 (README); el script solo advierte si no es 3.6 a 3.9
     - CPython publica soporte oficial de iOS (``Doc/using/ios.rst``): solo modo embebido, ``Python.xcframework`` con «Embed & Sign», mínimo iOS 13.0 por omisión
   * - Puente Objective-C
     - rubicon-objc 0.2.10, sustituido por un fork clonado en un commit fijo (``fe054117…``, rama ``send_super_fix``) durante la generación (``make_ios_project.sh``, líneas 160 a 180)
     - rubicon-objc sigue siendo el puente de BeeWare (no se investigó su versión actual)
   * - Módulos binarios
     - El script **borra** los ``.so`` de ``app_packages`` «since they don't work anyway on iOS»; ``libsecp256k1`` se enlaza en el ejecutable y se carga con ``sys.executable`` (exige «Symbols Hidden by Default = NO»)
     - La App Store exige que todo módulo binario sea un *framework* en ``Frameworks/``; CPython lo resuelve con archivos ``.fwork`` y Briefcase convierte las ruedas binarias (``ios.rst``; ``xcode.md``)
   * - Proyecto Xcode
     - Generado y luego parcheado: ``plutil`` sobre ``Info.plist``, ``IPHONEOS_DEPLOYMENT_TARGET = 10.0``, ``libxml2.tbd`` añadido a mano, desactivar *stripping* y *bitcode*. Los cambios hechos en Xcode se devuelven al repositorio con ``copy_back_changes.sh``
     - Briefcase mantiene ``Info.plist`` y permisos desde ``pyproject.toml``; CPython exige además manifiestos de privacidad (``.xcprivacy``) para ciertas bibliotecas desde abril de 2025
   * - Actividad
     - Último cambio funcional el 2021-11-23 («iOS 15 fixups»); último commit el 2023-10-10 (cadenas); sin construcción en CI
     - —
   * - **Conclusión**
     - **Configuración histórica.** Se conserva como evidencia de que un núcleo Python se reutilizó en una interfaz UIKit nativa, no como cadena adoptable
     - Cualquier evaluación de iOS debe partir de la cadena vigente de CPython o Briefcase y cualificarla con un experimento propio

3.6 Escritorio y distribución
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Plataforma
     - Mecanismo observado (código)
     - Observación
   * - Común
     - ``contrib/base.sh``, línea 197: Python 3.11.8 con SHA-256 del código fuente, para Windows, macOS y AppImage. Dependencias nativas compiladas por scripts propios (``make_secp``, ``make_zbar``, ``make_tor``…)
     - El Python de escritorio (3.11.8) difiere del de Android (3.13): **no hay intérprete único** entre plataformas
   * - Windows
     - Docker con Wine y MinGW (``x86_64-w64-mingw32``; ``i686`` comentado en ``build-wine/build.sh``, líneas 81 y 82); instalador de Python oficial verificado; PyInstaller con cargador recompilado; NSIS 3.06.1 con SHA-256; ``tor.exe`` integrado. El README declara construcción reproducible
     - Ejecutable e instalador ``.exe`` (no MSI ni MSIX); sin firma Authenticode en los scripts revisados (búsqueda de ``signtool`` sin resultados)
   * - macOS
     - ``make_osx``: Python compilado como *framework* con ``pyenv``, PyInstaller, ``dmgbuild``; ``codesign`` con *hardened runtime* «required for notarization»
     - No hay ``notarytool`` ni ``stapler`` en ``contrib/`` (búsqueda de ausencia): la notarización, si se hace, queda fuera del repositorio
   * - Linux
     - AppImage ``x86_64`` con ``appimagetool`` verificado por SHA-256 y parche de reproducibilidad de Python; distribución de fuentes; ``snap/snapcraft.yaml`` con ``grade: devel``
     - Sin AArch64, DEB, RPM ni Flatpak
   * - Firma y actualización
     - ``contrib/sign_packages``: firma GPG separada (script en Python 2). ``update_checker``: ``releases.json`` firmado con direcciones fijadas en el código; la aplicación **solo avisa**, no actualiza (``contrib/update_checker/README.md``)
     - Coincide con la evidencia previa de Electrum (aviso firmado que solo notifica)

3.7 Específico de Electron Cash frente a alternativas generales
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Específico o general
     - Fundamento
   * - Núcleo Python único reutilizado por escritorio, CLI, Android e iOS
     - **General** (alternativa «núcleo compartido en el mismo lenguaje»)
     - Se repite en Electrum (con otra cadena Android) y es la forma que describe CPython para móviles (modo embebido)
   * - Kotlin manipulando ``PyObject`` por nombre
     - Mecanismo general de Chaquopy; **el acoplamiento es específico**: no hay un contrato tipado entre interfaz y núcleo
     - ``Daemon.kt`` llama atributos y nombres de comandos como cadenas
   * - Interfaz nativa por plataforma (Kotlin en Android, UIKit en iOS, Qt en escritorio)
     - General
     - Electrum, en cambio, usa una interfaz Python (QML de Qt6) también en Android
   * - Condicionales de plataforma dentro del núcleo (``ANDROID_DATA``, ``sys.platform``)
     - Específico
     - ADR-0032 elige lo contrario: capacidades por responsabilidad seleccionadas en un único ensamblaje
   * - Complementos por interfaz (``available_for``)
     - General como patrón; específico en su forma
     - Equivale a declarar qué funcionalidad existe en cada interfaz
   * - Ruedas nativas versionadas en Git
     - Específico y condicionado por Chaquopy 17
     - ehangor ya decidió no versionar binarios grandes (ADR-0038, ADR-0039); las ruedas de Electron Cash pesan entre 25 y 436 KB
   * - Briefcase 0.2.6 con proyecto Xcode parcheado
     - Específico e histórico
     - §3.5
   * - Construcción reproducible en contenedores y requisitos fijados por hash
     - General
     - Escritorio y Android; coincide con la orientación de dependencias fijadas de ehangor (ADR-0002, ADR-0018)

4. Electrum como contraste
--------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Aspecto
     - Electrum (código, ``fa102a2``)
     - Diferencia con Electron Cash
   * - Cadena Android
     - python-for-android y Buildozer, ambos desde forks de ``spesmilo`` en commits fijados (``contrib/android/Dockerfile``, líneas 202 a 213); recetas locales con versiones y hashes (``p4a_recipes``); ``android.api = 36``, ``android.minapi = 26``, ``android.ndk = 28c``; *bootstrap* ``qt6`` (``buildozer_qml.spec``)
     - Electron Cash usa Chaquopy con Gradle estándar
   * - Interfaz Android
     - Python con QML de Qt6 (``electrum/gui/qml``); la de Kivy se retiró en 2023 (evidencia previa)
     - Electron Cash, Kotlin nativo
   * - iOS
     - No existe
     - Electron Cash, histórica
   * - Lección para ehangor
     - Dos cadenas vivas para el mismo problema (Python embebido en Android) con compromisos distintos: Chaquopy integra Python en una aplicación Gradle nativa; python-for-android empaqueta una aplicación Python completa con su propia cadena de compilación (inferencia a partir de la configuración leída)
     - —

5. Separación de dimensiones (§51)
----------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Perspectiva
     - Electron Cash
     - VoiceBlueprintPro
     - VLC
     - ehangor (autoridad vigente)
   * - Product Core
     - ``electroncash/`` en Python, con condicionales de plataforma
     - ``backend/`` en Python para escritorio; en móvil, la funcionalidad se **reimplementa** en Kotlin y Swift sobre un contrato común (``mobile/contract/SPEC.md``)
     - ``libvlc`` en C (repositorio ``vlc``)
     - Componentes del paquete ``ehangor`` con contratos públicos independientes de la presentación (ADR-0032, decisión 2)
   * - Platform Integration
     - Mezclada en el núcleo y en ``electroncash_gui/android`` (parches de ``threading``)
     - ``native/desktop-bridge`` en Rust con dependencias por ``target_os``; ``mobile/native/{android,ios}`` con JNI y *frameworks*
     - Bindings separados: ``libvlc-all`` (Maven), VLCKit (Swift Package), LibVLCSharp (NuGet)
     - Una capacidad por responsabilidad variable (ejecución, terminación, almacenamiento…), sin adaptador único (ADR-0032, decisión 4; SUP-C09)
   * - Application
     - Qt, Kotlin, UIKit en Python, terminal
     - Electron; Compose; SwiftUI
     - vlc-android (Kotlin), vlc-ios (Swift y Objective-C), VLC de escritorio (Qt)
     - CLI como primera interfaz; GUI de Windows, Android e iOS diferidas (visión, §9)
   * - Build & Distribution
     - ``contrib/``, ``android/Dockerfile``, ``ios/make_ios_project.sh``
     - ``packaging/``, ``store/``, ``fastlane/``, ``snap/``, ``mobile/native/*/build.sh`` con ``pins.json``
     - ``extras/package/{win32,apple,macosx,snap…}`` en ``vlc``; cada aplicación, su cadena
     - ``uv`` y ``pyproject.toml`` (ADR-0003); build de ffmpeg fuera del repositorio (ADR-0038, ADR-0039); perfil por canal propuesto (SUP-C12)
   * - Ejecución intensiva
     - Hilos de Python en el proceso de la aplicación; servicio en primer plano para que el proceso sobreviva
     - Motores nativos en el proceso móvil con cancelación cooperativa; WorkManager con servicio en primer plano ``mediaProcessing`` (Android) y ``BGContinuedProcessingTask`` (iOS 26); pausa por estado térmico y batería (``PhoneWorkflowWorker.kt``; ``PhoneJobs.swift``)
     - Decodificación en ``libvlc`` dentro del proceso de la aplicación
     - Pool de procesos en escritorio (ADR-0008, ADR-0034); en móvil, sin alternativa elegida; R-33 documenta la garantía menor de un ejecutor en hilos

**Distinción obligatoria.** Estas cuatro perspectivas no son repositorios: Electron Cash reúne las cuatro en un solo repositorio, VLC las reparte en varios y VoiceBlueprintPro las reúne en uno con lenguajes distintos. La organización de repositorios se trata aparte (§8).

6. Motor único multiplataforma (§52)
------------------------------------

6.1 Significado original y restricciones
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Decisión recuperada (decisión aprobada).** :doc:`ADR-0032 </architecture/decisions/adr-0032-reusable-engine-and-platform-capabilities>` (aceptada, 2026-11-26, por disposición del Responsable en la instrucción 2.3.0): «habrá aplicaciones para Windows (gráfica), Android e iOS, sin duplicar reglas ni reescribir el motor». La :doc:`visión </product/vision>` la recoge en el §5 («un motor reutilizable … con contratos funcionales independientes de la interfaz … respetando las capacidades de cada plataforma») y en el principio 2 del §10 («las reglas y contratos se definen una vez y todas las interfaces los reutilizan»).

**Contenido literal de la decisión:** (1) un modelo funcional único de casos de uso; (2) contratos públicos independientes de la presentación (operaciones, vistas versionadas, eventos, errores con código, progreso, capacidades); (3) un ensamblaje del producto; (4) capacidades por responsabilidad, sin adaptador de plataforma único; (5) el proceso es un mecanismo de escritorio, no el contrato; (6) identidades independientes de rutas; (7) ejecución local en Windows, sin alternativa elegida para móvil y sin servidor; (8) **no se elige tecnología** gráfica, móvil ni de transporte.

**Restricciones que la propia decisión registra:** la viabilidad en iOS de UC-03, UC-04, UC-15, UC-21, UC-24 y UC-26 queda *no demostrada*; Python solo se ejecuta embebido en Android e iOS; iOS no admite procesos y Android no los soporta oficialmente. La documentación oficial actual de CPython lo confirma (``Doc/library/intro.rst``, líneas 125 a 137: en Android crear subprocesos «is possible but officially unsupported» y no hay ``multiprocessing``; en iOS no hay ninguna forma de subproceso, multiproceso ni comunicación entre procesos).

**Lo que la decisión no dice.** No exige el mismo lenguaje, intérprete, binario, proceso ni backend en todas las plataformas. Tampoco dice que el motor deba ser código Python: dice que no se duplican **reglas** y que no se **reescribe** el motor. La tensión entre «no reescribir» y una plataforma donde el motor Python no fuera viable no está resuelta por la decisión.

6.2 Interpretaciones posibles y consecuencias
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Ninguna interpretación se adopta aquí. La columna «Contemplada por ADR-0032» distingue lo que el texto dice de lo que no dice.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Interpretación
     - Contemplada por ADR-0032
     - Referencia que la muestra
     - Consecuencias si se adoptara
   * - **Identidad funcional común** (mismos casos de uso, reglas y resultados)
     - Sí (decisión 1)
     - VoiceBlueprintPro: «A feature ships on both or on neither» (``SPEC.md``)
     - Exige pruebas de aceptación comunes por plataforma; admite implementaciones distintas
   * - **Código fuente común** (el mismo código del motor en todas las plataformas)
     - Implícita en «no reescribir el motor», no explícita
     - Electron Cash (``electroncash/`` en escritorio, Android e iOS)
     - Exige un intérprete o compilación viable en cada plataforma; en iOS y Android, Python embebido sin procesos (R-33); arrastra condicionales de plataforma si no se separan capacidades
   * - **Runtime común** (mismo intérprete o máquina virtual)
     - No
     - Electron Cash **no** lo cumple: Python 3.11.8 en escritorio y 3.13 en Android
     - Fijar un único intérprete ata la evolución de todas las plataformas a la más lenta; Chaquopy exige que el Python de construcción coincida con el del dispositivo
   * - **Bibliotecas comunes** (mismos binarios nativos con bindings por plataforma)
     - No
     - VLC (``libvlc`` con ``libvlc-all``, VLCKit y LibVLCSharp); VoiceBlueprintPro (llama.cpp, sherpa-onnx, OmniVoice por JNI y *frameworks*)
     - Cada biblioteca necesita su cadena por plataforma, su alineación de 16 KB, su empaquetado como *framework* en iOS y su aviso de licencia
   * - **Contratos equivalentes** (operaciones, vistas, eventos y errores con el mismo significado)
     - Sí (decisión 2)
     - VoiceBlueprintPro (``openapi.json`` generado del backend, contrato de la aplicación móvil)
     - Permite implementaciones distintas detrás del contrato; exige versionado y verificación de conformidad
   * - **Datos interoperables** (los resultados y el estado se pueden mover entre plataformas)
     - Parcial (decisión 6, identidades sin rutas; ADR-0033 y SUP-C08)
     - VoiceBlueprintPro (``project-fixtures`` compartidos)
     - Exige formato de persistencia portable y migraciones (SUP-C10)
   * - **Procesamiento compartido** (el mismo trabajo puede ejecutarse en otro equipo)
     - No (decisión 7 deja abierta la ejecución híbrida en móvil)
     - VoiceBlueprintPro (el teléfono puede usar los motores del equipo del Usuario por LAN o URL)
     - Introduce emparejamiento, seguridad del canal y estados distribuidos; ninguna infraestructura remota se declara necesaria (diseño, §18.9)
   * - **Servicio común** (un proceso o servidor del que dependen las interfaces)
     - Rechazado por ahora (opción 3: cliente-servidor)
     - VoiceBlueprintPro (backend FastAPI para la interfaz Electron)
     - Añade una frontera de red; contradice la opción elegida mientras no haya necesidad demostrada
   * - **Integraciones específicas de plataforma**
     - Sí (decisión 4: capacidades por responsabilidad)
     - Todas las referencias
     - Es la forma de cumplir «respetando las capacidades de cada plataforma» sin un adaptador único

**Consecuencia para una decisión posterior (propuesta).** Las interpretaciones que ADR-0032 contempla explícitamente (identidad funcional, contratos equivalentes, integraciones específicas y, en parte, datos interoperables) son compatibles con varias estrategias del §7. «Código fuente común» y «runtime común» son interpretaciones más fuertes que la decisión no impone; si el Responsable las quisiera, deberían declararse y cualificarse en iOS y Android con un experimento propio. Disposición: DEFERRED (decisión del Responsable).

7. Comparación de estrategias (§53)
-----------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Estrategia
     - Referencias observadas
     - Problema que resuelve
     - Compromisos observados o documentados
   * - Núcleo compartido en el lenguaje de escritorio, embebido en móvil
     - Electron Cash (Chaquopy), Electrum (python-for-android)
     - Reglas y lógica escritas una vez
     - Sin procesos en iOS ni ``multiprocessing`` en Android; ruedas binarias por plataforma; puente sin tipos; GIL compartido con la interfaz (``daemon.py``); dependencia de una cadena de terceros
   * - Aplicaciones nativas que reimplementan sobre un contrato común
     - VoiceBlueprintPro (Kotlin y Compose, Swift y SwiftUI)
     - Experiencia y APIs nativas completas (WorkManager, ``BGTaskScheduler``)
     - La lógica se escribe varias veces; el contrato y las pruebas comunes son la única garantía de equivalencia
   * - Frameworks multiplataforma de interfaz
     - PocketPal AI y Open Edge AI (React Native 0.87.1 y 0.85.3)
     - Una interfaz para Android e iOS
     - La inferencia sigue siendo nativa (``llama.rn``, ``whisper.rn``, LiteRT-LM por Maven); un tercer lenguaje entre interfaz y motor
   * - Backend de escritorio con interfaz separada
     - VoiceBlueprintPro (Python FastAPI y Electron)
     - Reutilizar el motor Python en escritorio con una interfaz web
     - Frontera de proceso y de red local; no se traslada a móvil
   * - Runtimes móviles de inferencia como dependencia
     - Google AI Edge Gallery (``litertlm-android`` 0.18.1), Open Edge AI (``litertlm-android`` 0.11.0, MediaPipe 0.10.35)
     - Inferencia optimizada sin compilar el motor
     - Dependencia de un artefacto binario de terceros y de su calendario; ``minSdk`` 31 en Gallery
   * - Bibliotecas nativas integradas compiladas por el proyecto
     - VoiceBlueprintPro (JNI con alineación de 16 KB; XCFrameworks), MNN (CMake ``externalNativeBuild``, solo ``arm64-v8a``)
     - Control de versión, símbolos y aceleración
     - Cadena NDK y Xcode propia; aislamiento de ABI entre copias de GGML; avisos de licencia por componente
   * - Biblioteca nativa común con bindings por plataforma y repositorio
     - VLC (``libvlc``; ``libvlc-all``, VLCKit 4.0.0-a26 por SPM, LibVLCSharp)
     - Un motor maduro para muchas aplicaciones y lenguajes
     - Versionado coordinado entre repositorios; vlc-ios fija una versión de VLCKit de designación ``4.0.0-a26`` (inferencia: una versión preliminar)
   * - Procesos independientes
     - Electron Cash en escritorio (``tor`` como proceso, ``controller.py``); ehangor en escritorio (pool de procesos, ffmpeg)
     - Aislamiento y terminación de trabajo externo
     - No disponible en iOS; no soportado oficialmente en Android; Electron Cash delega Tor a otra aplicación en Android
   * - Servicios locales
     - VoiceBlueprintPro (backend local)
     - Varios clientes sobre un motor
     - Rechazado por ahora en ehangor (ADR-0032, opción 3)
   * - Equipos vinculados
     - VoiceBlueprintPro (teléfono que usa el equipo del Usuario por LAN, Tailscale o URL, sin relay ni cuentas)
     - Procesamiento pesado fuera del teléfono
     - Emparejamiento, disponibilidad del equipo, seguridad; la decisión 7 de ADR-0032 no lo impide ni lo elige
   * - Contratos comunes generados
     - VoiceBlueprintPro (``openapi.json``, ``tokens.json`` y catálogos generados, «never hand-edit»)
     - Evitar divergencia manual entre implementaciones
     - Requiere generación reproducible y verificación en cada plataforma

8. Organización de repositorios (§54)
-------------------------------------

Se registran alternativas y criterios. **No se crean repositorios ni se decide la organización** (§5).

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Criterio
     - Monorepo (Electron Cash, VoiceBlueprintPro, MNN)
     - Multirepo (VLC: ``vlc``, ``vlc-android``, ``vlc-ios``, VLCKit, LibVLCSharp)
     - Híbrido
   * - Reutilización
     - Directa por ruta: Gradle incluye ``../..`` (Electron Cash); el Dockerfile Android copia incluso archivos de iOS
     - Por artefacto publicado (Maven, SPM, NuGet)
     - Núcleo publicado y aplicaciones juntas, o al revés
   * - Cohesión y acoplamiento
     - Facilita cambios transversales; también acoplamientos accidentales (cadenas Android desde ``ios/``)
     - Fronteras explícitas por artefacto
     - Depende de qué se separe
   * - Evolución independiente
     - Una plataforma abandonada queda en el árbol (``ios/`` de Electron Cash, sin cambios funcionales desde 2021)
     - Cada aplicación avanza a su ritmo y fija la versión del binding que consume (``exactVersion``)
     - Plataformas con calendario propio en repositorios propios
   * - Control de versiones y publicación
     - Una versión del núcleo leída por cada cadena (``version.py`` desde Gradle y ``setup.py`` de iOS)
     - Versiones fijadas entre repositorios (``exactVersion`` en vlc-ios)
     - Requiere política de compatibilidad
   * - Compatibilidad y construcción
     - Una sola revisión construye todo; cada cadena con sus herramientas (Docker, Wine, Xcode)
     - Cada repositorio con su cadena
     - Mezcla
   * - Dependencias y pruebas
     - Un solo archivo de requisitos con variantes por plataforma (``deterministic-build``)
     - Pruebas de integración entre repositorios más difíciles
     - —
   * - Trazabilidad
     - Un solo historial; ``git log`` por directorio basta para saber que ``ios/`` es histórico
     - Trazabilidad entre repositorios por versiones
     - —
   * - Licencias
     - Componentes con licencias distintas conviven (``ios/`` con licencia propia; VoiceBlueprintPro AGPL con 17 avisos nativos)
     - Cada repositorio con su licencia (vlc-ios GPL y MPL; LibVLCSharp LGPL)
     - Permite aislar componentes con licencias incompatibles
   * - Mantenimiento y complejidad operativa
     - Una sola automatización (``.github/workflows``)
     - Automatización por repositorio y coordinación de publicaciones
     - Mayor complejidad de coordinación

**Condición vigente de ehangor.** El Responsable no autoriza crear repositorios del producto en esta instrucción, el repositorio no usa GitHub Actions (preferencia registrada del proyecto) y la referencia ``yt-dlp-gui-clone`` es solo espacio de referencia. Disposición: DEFERRED.

9. Construcción y empaquetado por plataforma (§55 a §59)
--------------------------------------------------------

9.1 Windows
~~~~~~~~~~~

**Restricciones vigentes recuperadas (decisión aprobada):** Windows 10/11 x64 es la plataforma soportada y Windows ARM64 queda fuera de alcance por ahora, porque ``deno`` solo publicaba rueda ``win_amd64`` (:doc:`ADR-0004 </architecture/decisions/adr-0004-windows-x64-target-platform>`; SUP-C01, SUP-C06); la build de ffmpeg es ``win64-lgpl-shared`` (ADR-0018) y se instala en ``%LOCALAPPDATA%`` (:doc:`ADR-0039 </architecture/decisions/adr-0039-ffmpeg-build-in-user-data-directory>`), con la rama de Windows **probada solo con entradas simuladas en Linux**; la validación en Windows es una campaña única al final (ADR-0021) y Smart App Control desactivado es precondición en E1 (ADR-0026). La :doc:`lista de riesgos </project-management/risk-list>` mantiene abiertos los riesgos que dependen de Windows hasta la campaña T42. **Nada de este documento constituye una verificación en Windows**: todo lo que sigue es documentación o inspección estática.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Documentación oficial o referencia
     - Disposición para ehangor
   * - Empaquetado
     - Microsoft distingue paquete MSIX (con identidad de paquete), paquete con ubicación externa (identidad con el instalador existente) y aplicación sin empaquetar (MSI, EXE, xcopy); la identidad de paquete es necesaria para tareas en segundo plano, notificaciones, asociaciones por manifiesto y las Windows AI APIs (``learn.microsoft.com``, «Packaging overview»). Electron Cash produce un instalador NSIS ``.exe`` sin empaquetar
     - NEW_CANDIDATE para SUP-C12 (perfil por canal): el paquete condiciona qué APIs de Windows están disponibles. Hoy la distribución es el clon con ``uv sync`` (SUP-C07)
   * - Firma
     - La Microsoft Store re-firma MSIX; la distribución directa requiere un certificado de una autoridad (Azure Artifact Signing recomendado); SmartScreen se basa en reputación; sin firma, bloqueo fuerte (``learn.microsoft.com``, «Code signing options»). La página no trata Smart App Control
     - EXTENDS_EXISTING sobre ADR-0026 (firma diferida a Transición)
   * - Arquitecturas
     - Electron Cash solo construye ``x86_64`` (``i686`` comentado). LibVLCSharp publica LibVLC para Windows en un paquete aparte
     - ALREADY_COVERED por ADR-0004 (ARM64 fuera de alcance); la causa citada (``deno``) es un dato de 2026-11 que conviene revisar al reabrir la decisión
   * - Cadena nativa (Windows SDK, MSVC, CMake, DLL)
     - Electron Cash compila sus dependencias nativas con MinGW en Linux, no con MSVC. ehangor no compila código nativo: usa ruedas y la build de ffmpeg
     - NOT_APPLICABLE mientras ehangor no compile código nativo; DEFERRED si un runtime de inferencia lo exigiera
   * - Actualización y dependencias
     - Electron Cash solo avisa de versiones con un ``releases.json`` firmado
     - ALREADY_COVERED por BR-51 y UC-32 (comprobación de versiones por el canal de instalación que solo informa)
   * - Detección de recursos y aceleración de inferencia
     - Fuera del alcance de este documento (investigación de inferencia y recursos)
     - DEFERRED

9.2 Linux
~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Documentación oficial o referencia
     - Disposición
   * - AppImage
     - Electron Cash: AppImage ``x86_64`` reproducible con Python 3.11 compilado y ``appimagetool`` verificado (``contrib/build-linux/appimage/_build.sh``)
     - DEFERRED (Linux es decisión de soporte, SUP-C06)
   * - Flatpak
     - Runtimes compartidos, bibliotecas incluidas, *sandbox* y portales (``docs.flatpak.org``, «Basic concepts»); la página no trata arquitecturas
     - DEFERRED; el *sandbox* afectaría a la ubicación de datos de ADR-0039 (inferencia)
   * - Snap
     - Electron Cash y VoiceBlueprintPro tienen ``snapcraft.yaml``; el de Electron Cash con ``grade: devel``
     - DEFERRED
   * - DEB, RPM
     - Ninguna referencia investigada los produce; no se consultó documentación primaria
     - UNVERIFIED
   * - GCC, Clang, bibliotecas compartidas o estáticas, AArch64, controladores, backends de inferencia
     - ehangor se prueba hoy en Linux x86_64 sin compilar código nativo; los backends de inferencia corresponden a la otra investigación
     - DEFERRED

9.3 macOS
~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Documentación oficial o referencia
     - Disposición
   * - Firma y notarización
     - Fuera de la Mac App Store el software firmado con Developer ID debe notarizarse desde macOS 10.15; requisitos: firma de todos los ejecutables, certificado Developer ID, *hardened runtime*, sello de tiempo seguro y sin ``get-task-allow``; se notarizan apps, imágenes de disco y paquetes planos con ``notarytool`` y ``stapler``; ``altool`` no se acepta desde el 2023-11-01 (Apple, «Notarizing macOS software before distribution»)
     - DEFERRED (macOS no es plataforma objetivo; ADR-0039 lo trata con la regla XDG)
   * - APP, DMG, PKG
     - Electron Cash: aplicación PyInstaller y DMG con ``dmgbuild``; firma con *hardened runtime*; sin notarización en el repositorio
     - DEFERRED
   * - Apple Silicon y x86_64
     - Electron Cash no declara arquitectura en ``make_osx`` (búsqueda de ``arm64`` y ``universal2`` sin resultados); VoiceBlueprintPro separa bibliotecas Intel y Apple Silicon en CI
     - UNVERIFIED para Electron Cash
   * - Metal, MLX, Core ML
     - Runtimes de inferencia: los cubre la investigación de inferencia. VoiceBlueprintPro activa Metal solo en iOS y prueba en macOS con CPU
     - DEFERRED

9.4 Android
~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Documentación oficial
     - Referencias (código)
     - Disposición
   * - SDK, Gradle, Kotlin, Java, Jetpack Compose
     - —
     - Electron Cash: AGP 8.9.1, Kotlin 2.1.0, JDK 17, vistas XML. VoiceBlueprintPro y Gallery: Compose
     - DEFERRED (no se elige tecnología, ADR-0032, decisión 8)
   * - NDK, CMake, JNI, bibliotecas ``.so``
     - Las apps con ``.so`` deben recompilarse para 16 KB; AGP 8.5.1 o superior y NDK r28 o superior alinean por omisión; con r27 o anterior, opciones de enlazado ``-Wl,-z,max-page-size=16384`` (página oficial de 16 KB)
     - VoiceBlueprintPro: NDK 27.1.12297006 con alineación de 16 KB declarada; MNN: CMake ``externalNativeBuild``; Gallery: ``liblitertlm_jni.so`` por Maven
     - ALREADY_COVERED por SUP-C13 y R-36; se añade la precisión de herramientas (EXTENDS_EXISTING)
   * - Python embebido
     - CPython: Android solo en modo embebido; herramientas Briefcase, Buildozer, Chaquopy, Flet, pyqtdeploy, Termux; releases de Android en python.org (``Doc/using/android.rst``). Chaquopy: ``minSdk`` 24, sin ``multiprocessing`` (``android.rst``, líneas 528 a 535), ``HOME`` en el almacenamiento interno, ``stdin`` siempre EOF
     - Electron Cash (Chaquopy 17.0.0, Python 3.13); Electrum (python-for-android)
     - EXTENDS_EXISTING sobre el diseño, §18.9 (Chaquopy como alternativa prioritaria): existe además un Python oficial para Android que no se ha cualificado
   * - ABI ``arm64-v8a`` y ``x86_64``
     - Chaquopy: ``armeabi-v7a`` y ``x86`` solo hasta Python 3.11
     - Todas las referencias Android observadas filtran ``arm64-v8a`` (más ``x86_64`` salvo MNN)
     - ALREADY_COVERED (§16.8)
   * - APK y AAB
     - AAB obligatorio para aplicaciones nuevas en Google Play desde agosto de 2021; límite de 4 GB comprimidos; Play Asset Delivery y Play Feature Delivery para contenido grande (página oficial de App Bundle). Que los pesos de modelos deban ir en *asset packs* es una inferencia, no una afirmación de la página
     - Electron Cash: APK. Briefcase: AAB por omisión
     - NEW_CANDIDATE para SUP-C12 y SUP-C13 (formato de paquete por canal)
   * - WorkManager y servicios en primer plano
     - WorkManager gestiona un servicio en primer plano para trabajos largos; tipo obligatorio desde API 34; en Android 16 los trabajos largos pueden agotar la cuota de ``JobScheduler`` («Support for long-running workers»). ``dataSync`` y ``mediaProcessing``: 6 h cada 24 h con target 35 o superior («Foreground service timeouts»)
     - Electron Cash: servicio ``dataSync`` sin ``onTimeout``. VoiceBlueprintPro: ``CoroutineWorker`` con ``FOREGROUND_SERVICE_TYPE_MEDIA_PROCESSING`` (API 35 o superior) o ``DATA_SYNC``
     - NEW_CANDIDATE para R-33 y para la operación desatendida (C07): una cola larga en Android tiene un presupuesto de ejecución en primer plano
   * - Restricciones de ejecución y presión de memoria
     - El sistema mata procesos para recuperar memoria según su importancia; un servicio en primer plano coloca el proceso como «visible» («Processes and app lifecycle»)
     - Electron Cash: guardado periódico cada 300 s
     - ALREADY_COVERED por NEED-02 y BR-54; aporta evidencia
   * - Estado térmico y batería
     - —
     - VoiceBlueprintPro pausa con ``THERMAL_STATUS_CRITICAL`` o batería inferior al 5 % sin cargar
     - EXTENDS_EXISTING sobre C09 (administración de recursos)
   * - MediaCodec
     - No investigado aquí (investigación multimedia)
     - —
     - DEFERRED
   * - Permisos y almacenamiento
     - Chaquopy: escribir en rutas relativas a ``HOME`` (almacenamiento interno, persiste hasta desinstalar)
     - Electron Cash: ``CAMERA``, ``FOREGROUND_SERVICE``, ``FOREGROUND_SERVICE_DATA_SYNC``, ``INTERNET``
     - DEFERRED (SUP-C12 ya prevé el acceso a archivos por canal)
   * - Distribución y actualización de código
     - Google Play prohíbe descargar código ejecutable salvo el que corre en un intérprete con acceso indirecto a las APIs (R-35, ya registrado)
     - —
     - ALREADY_COVERED por R-35

9.5 iOS e iPadOS
~~~~~~~~~~~~~~~~

El Android NDK no interviene en iOS: la cadena es Xcode con el iOS SDK y Clang.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Documentación oficial
     - Referencias (código)
     - Disposición
   * - Xcode, Swift, SwiftUI, UIKit, Objective-C, interfaces C
     - —
     - Electron Cash: UIKit desde Python (rubicon-objc) y Objective-C (histórico). VoiceBlueprintPro: SwiftUI y un *shim* C (``VSNative``) con firmas de retrollamada fijas
     - DEFERRED (ADR-0032, decisión 8)
   * - Python embebido
     - Solo modo embebido con ``Python.xcframework``; cada módulo binario como *framework* en ``Frameworks/``; parche de cumplimiento de la App Store en la biblioteca estándar; manifiestos de privacidad desde abril de 2025 (``Doc/using/ios.rst``). Sin subprocesos ni IPC (``Doc/library/intro.rst``)
     - Electron Cash: cadena histórica (§3.5)
     - EXTENDS_EXISTING sobre el diseño, §18.9 («iOS: pendiente de cualificación específica»): ya existe documentación oficial de CPython que define la integración
   * - Frameworks, XCFrameworks, IPA, simuladores
     - Briefcase no produce un artefacto distribuible; se distribuye con Xcode (``xcode.md``)
     - VoiceBlueprintPro: XCFrameworks dinámicos (llama, OmniVoice, *embed and sign*) y estáticos (sherpa, ONNX Runtime), *slices* de dispositivo y simulador; la validación exige Xcode completo
     - DEFERRED
   * - BackgroundTasks
     - ``BGProcessingTask`` (iOS 13): solo con el dispositivo inactivo y se termina cuando el usuario lo usa. ``BGContinuedProcessingTask`` (iOS y iPadOS 26): empieza en primer plano, se muestra como Live Activity cancelable, el sistema puede terminarla y prioriza terminar las que no informan progreso; uso de GPU con un *entitlement* específico (documentación de Apple)
     - VoiceBlueprintPro usa ambos mecanismos (``PhoneJobs.swift``; ``UIBackgroundModes`` ``processing``)
     - NEW_CANDIDATE para la visión §6 («en iOS la ejecución en segundo plano no está garantizada»): desde iOS 26 existe un mecanismo para continuar un trabajo iniciado por el usuario, con terminación posible
   * - Memoria y Jetsam
     - ``com.apple.developer.kernel.increased-memory-limit`` (iOS 15): solo algunos modelos; consultar ``os_proc_available_memory``; la app debe funcionar sin la memoria adicional (documentación de Apple)
     - PocketPal AI declara ``increased-memory-limit`` y ``extended-virtual-addressing`` (``PocketPal.entitlements``, líneas 32 y 41)
     - EXTENDS_EXISTING sobre C09 y R-39 (variabilidad del hardware)
   * - Sandbox, firma, provisioning
     - Perfiles de cuentas gratuitas caducan a los 7 días; dispositivos físicos con modo desarrollador (``xcode.md``)
     - —
     - DEFERRED
   * - Descarga de datos, modelos y código ejecutable
     - Guía 2.5.2: no descargar, instalar ni ejecutar código que introduzca o cambie funcionalidades; guía 2.4.2: no agotar batería ni generar calor excesivo; guía 5.2.3: descarga de medios de terceros. **Ninguna guía menciona modelos de aprendizaje automático** (lectura completa de la página, 2026-11-29)
     - VoiceBlueprintPro descarga modelos desde un catálogo con aceptación de licencia local
     - UNVERIFIED: no está cualificado si descargar pesos de un modelo entra en 2.5.2; ALREADY_COVERED en lo que toca a código (R-35) y a medios (R-34)
   * - Metal, Core ML, MLX, Accelerate, AVFoundation
     - Investigación de inferencia y multimedia
     - VoiceBlueprintPro: Metal activado en iOS con un parche propio de transferencias de GGML
     - DEFERRED

9.6 Integración nativa por plataforma (parte de la matriz Runtime–Plataforma)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Solo se registra **cómo se integra** un componente nativo o un intérprete en cada plataforma, observado en las referencias o documentado. La viabilidad de cada runtime de inferencia es de la otra investigación.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Mecanismo de integración
     - Windows
     - Linux
     - macOS
     - Android
     - iOS e iPadOS
   * - Intérprete Python
     - Proceso; Python oficial (Electron Cash, ehangor)
     - Proceso; AppImage con Python compilado (Electron Cash)
     - Proceso; Python como *framework* (Electron Cash)
     - Embebido: Chaquopy (Electron Cash), python-for-android (Electrum), Python oficial para Android (documental, sin referencia observada)
     - Embebido: ``Python.xcframework`` (CPython, Briefcase); Briefcase 0.2.6 (Electron Cash, histórico)
   * - Biblioteca nativa cargada por ``ctypes``
     - ``.dll`` (``secp256k1.py``)
     - ``.so``
     - ``.dylib``
     - ``.so`` dentro de una rueda (``coincurve``)
     - Enlazada en el ejecutable (Electron Cash); *framework* por módulo (CPython)
   * - Biblioteca C o C++ con binding propio
     - LibVLCSharp con LibVLC en paquete aparte
     - —
     - VoiceBlueprintPro (bibliotecas para pruebas en CPU)
     - JNI ``.so`` alineado a 16 KB (VoiceBlueprintPro); CMake ``externalNativeBuild`` (MNN)
     - XCFramework dinámico o estático (VoiceBlueprintPro); VLCKit por SPM (vlc-ios)
   * - Artefacto de runtime publicado
     - —
     - —
     - —
     - AAR o Maven: ``litertlm-android``, MediaPipe, ``libvlc-all``, AAR de sherpa-onnx
     - Swift Package (VLCKit)
   * - Módulo nativo de un framework de interfaz
     - —
     - —
     - —
     - ``llama.rn``, ``whisper.rn`` (PocketPal AI)
     - ``llama.rn``, ``whisper.rn`` (PocketPal AI)
   * - Proceso externo
     - ``tor.exe`` (Electron Cash); ffmpeg y pool de procesos (ehangor)
     - ``tor`` integrado o del sistema
     - ``tor`` integrado
     - Posible, no soportado oficialmente (CPython); Electron Cash lo delega a otra aplicación
     - No disponible (CPython)

10. Artefactos y ciclos de distribución (§60)
---------------------------------------------

La columna «ehangor hoy» separa lo decidido de lo pendiente. **Lo decidido para FFmpeg (ADR-0038, ADR-0039) no se extiende a los demás artefactos**: cada fila con «pendiente» requiere su propia decisión.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Artefacto
     - Procedencia y versionado
     - Construcción o adquisición; verificación y firma
     - Almacenamiento, instalación, actualización y eliminación
     - Redistribución
     - Observado en referencias
     - ehangor hoy
   * - Código de aplicación
     - Git; versión del paquete
     - Construcción desde el clon; firma del paquete por canal
     - Instalación por canal
     - Licencia del producto (The Unlicense, ADR-0007)
     - Electron Cash: ``version.py`` leído por Gradle y por ``setup.py`` de iOS
     - Clon con ``uv sync`` (SUP-C07)
   * - Código de runtimes (motores)
     - Repositorio y commit del tercero
     - Compilación desde fuente fijada por commit y SHA-256, o artefacto binario publicado
     - Dentro del paquete (móvil) o junto a él
     - Licencia del motor, distinta de la del producto
     - VoiceBlueprintPro: ``pins.json`` y ``source-checksums.json``, fallo cerrado ante una fijación sin hash
     - Pendiente
   * - Dependencias de construcción
     - Versiones fijadas
     - Verificación por hash
     - Fuera del producto instalado
     - No se redistribuyen
     - Electron Cash: ``deterministic-build`` con hashes; ``appimagetool``, NSIS y Python verificados por SHA-256
     - ``uv.lock`` (ADR-0003); JAR de PlantUML fuera del repositorio
   * - Bibliotecas nativas
     - Fuente o rueda fijada
     - Compilación por plataforma y ABI; alineación de 16 KB en Android; *framework* firmado en iOS
     - Dentro del paquete
     - Avisos de licencia por componente y, con GPL, fuente correspondiente
     - Electron Cash: ruedas versionadas en Git; VoiceBlueprintPro: 17 avisos verificados por script
     - Solo ruedas resueltas por ``uv``; pendiente para móvil (R-36)
   * - Ejecutables
     - Build del tercero
     - Manifiesto con SHA-256
     - Datos del usuario, fuera del repositorio
     - Según licencia
     - Electron Cash: ``tor.exe`` integrado en Windows
     - **Decidido solo para ffmpeg** (ADR-0038, ADR-0039)
   * - Paquetes de aplicación
     - Versión del producto
     - Firma por canal (Authenticode o MSIX, Developer ID y notarización, firma de Play, distribución de Xcode)
     - Instalación y actualización por canal; perfil por canal propuesto
     - Canal
     - Electron Cash: ``.exe`` NSIS, DMG, AppImage, APK; firmas GPG separadas
     - Pendiente (SUP-C12, ADR-0026)
   * - Pesos de modelos
     - Catálogo con procedencia
     - Descarga bajo demanda verificada por hash
     - Fuera del paquete y de Git; eliminación por el Usuario
     - Licencia del modelo, separada del motor (R-37)
     - VoiceBlueprintPro: ninguna construcción descarga modelos; catálogo compartido con aceptación local
     - Pendiente (UC-39, R-37)
   * - Tokenizers
     - Con el modelo
     - Igual que los pesos
     - Igual que los pesos
     - Licencia del modelo
     - No investigado por separado
     - Pendiente
   * - Configuraciones de modelos
     - Con el modelo o con el catálogo
     - Verificación con el catálogo
     - Junto al modelo
     - —
     - VoiceBlueprintPro: ``models.json`` generado desde ``models.source.json``
     - Pendiente
   * - Catálogo de modelos
     - Versionado con la aplicación o publicado
     - Si se descarga, firma o hash
     - Datos de la aplicación
     - —
     - VoiceBlueprintPro: catálogo en ``mobile/contract``
     - Pendiente
   * - Datos del usuario
     - Del Usuario
     - —
     - Datos de la aplicación por plataforma; conservados en actualizaciones
     - No se redistribuyen
     - Electron Cash: ``user_dir`` por plataforma; Android en el almacenamiento interno
     - BR-54; SUP-C10
   * - Resultados generados
     - Derivados, con procedencia
     - —
     - Ubicación elegida por el Usuario
     - Del Usuario
     - —
     - Procedencia (visión, principio 4); ADR-0033
   * - Datos temporales
     - —
     - —
     - Temporal del sistema; borrado al terminar
     - —
     - Electron Cash iOS: limpieza de ``*.tmp`` en el arranque
     - ADR-0039 (zip temporal, extracción a medias junto a la build)

11. Licencias (§106 y §107)
---------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Componente
     - Licencia
     - Consecuencia para la investigación
   * - Electron Cash (aplicación), Electrum
     - MIT
     - Ideas y estructura citables con su aviso; **no se copia código** en esta instrucción (§108)
   * - Electron Cash ``ios/``
     - Archivos ``LICENCE`` y ``LICENSE`` propios (no se compararon en detalle)
     - UNVERIFIED si difieren de la licencia raíz
   * - Chaquopy
     - MIT (``LICENSE.txt``); primera versión de código abierto 12.0.1, del 2022-07-24 (``changelog.rst``); las anteriores tenían restricciones de licencia
     - Dependencia de construcción y runtime posible; no se incorpora
   * - Briefcase, rubicon-objc
     - BSD-3-Clause (Briefcase); rubicon-objc no verificado
     - —
   * - CPython
     - PSF
     - —
   * - VoiceBlueprintPro
     - AGPL-3.0; componentes nativos con 17 avisos, incluido GPL-3.0 (eSpeak NG)
     - Solo estructura. La AGPL no detiene la investigación (§107); cualquier reutilización exigiría análisis específico
   * - VLC, vlc-android, vlc-ios, LibVLCSharp
     - VLC con ``COPYING`` (GPL-2.0) y ``COPYING.LIB`` (LGPL-2.1); no se comprobó qué archivos de ``libvlc`` cubre cada una. GPL-2.0 (vlc-android); GPL-2.0 o posterior y MPL-2.0 (vlc-ios); LGPL-2.1 (LibVLCSharp)
     - Uso como biblioteca conforme a LGPL es una modalidad distinta de copiar la aplicación GPL
   * - PocketPal AI, Open Edge AI; Gallery, MNN
     - MIT; Apache-2.0
     - Licencia de la aplicación; los modelos y runtimes que usan tienen licencias propias (R-37)

12. Lo que no se adapta
-----------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Motivo
     - Disposición
   * - Cadena iOS de Electron Cash (Briefcase 0.2.6, Python 3.6, fork de rubicon-objc, Xcode parcheado, ``.so`` borrados)
     - Histórica: sin cambios funcionales desde 2021, sin CI, contraria a las reglas actuales de *frameworks* binarios
     - NOT_APPLICABLE como solución; se conserva como evidencia histórica
   * - Condicionales de plataforma dentro del núcleo
     - Contradicen ADR-0032 (capacidades por responsabilidad)
     - NOT_APPLICABLE
   * - Puente sin tipos (nombres de atributos como cadenas)
     - Contradice los contratos públicos de ADR-0032 (decisión 2)
     - NOT_APPLICABLE
   * - Ruedas nativas versionadas en Git
     - ehangor no versiona binarios (ADR-0038)
     - NOT_APPLICABLE
   * - Firma con GPG desde un script de Python 2
     - Python 2 sin soporte
     - NOT_APPLICABLE
   * - GitHub Actions como cadena de construcción
     - El proyecto no usa GitHub Actions (preferencia registrada)
     - NOT_APPLICABLE; los procedimientos reproducibles en contenedor sí son aplicables como idea
   * - Delegar Tor a otra aplicación en Android
     - Exige al Usuario una aplicación aparte (contrario a NEED-03)
     - NOT_APPLICABLE como patrón general

13. Disposición de hallazgos (§134)
-----------------------------------

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Hallazgo
     - Evidencia
     - Disposición
     - Autoridad afectada
   * - MP-01
     - Electron Cash fija Chaquopy 17.0.0 con Python 3.13, ``minSdk`` 24, target 36, ABI ``arm64-v8a`` y ``x86_64``; la cadena Android es vigente pero no la última (17.2.0)
     - Código y documental
     - EXTENDS_EXISTING
     - Análisis de requisitos, §16.8; diseño, §18.9
   * - MP-02
     - La cadena iOS de Electron Cash es histórica; la vigente es ``Python.xcframework`` de CPython o Briefcase actual, con módulos binarios como *frameworks*
     - Código y documental
     - EXTENDS_EXISTING
     - Diseño, §18.9 (iOS pendiente de cualificación)
   * - MP-03
     - Electron Cash no tiene runtime común: Python 3.11.8 en escritorio y 3.13 en Android
     - Código
     - EXTENDS_EXISTING
     - ADR-0032 (interpretación)
   * - MP-04
     - El núcleo de Electron Cash contiene condicionales de plataforma y un puente sin tipos
     - Código
     - NOT_APPLICABLE
     - ADR-0032, decisiones 2 y 4
   * - MP-05
     - ADR-0032 contempla identidad funcional, contratos equivalentes, integraciones específicas y, en parte, datos interoperables; no impone código, runtime, bibliotecas, servicio ni procesamiento comunes
     - Decisión aprobada leída e inferencia
     - DEFERRED
     - ADR-0032; visión §5 y §10
   * - MP-06
     - Servicios en primer plano ``dataSync`` y ``mediaProcessing`` limitados a 6 h cada 24 h con target 35 o superior; WorkManager con trabajos largos puede agotar cuota en Android 16
     - Documental; código (Electron Cash sin ``onTimeout``)
     - NEW_CANDIDATE
     - R-33; C07; SUP-C13
   * - MP-07
     - ``BGContinuedProcessingTask`` (iOS 26) permite continuar en segundo plano un trabajo iniciado por el usuario, con terminación posible y prioridad a las tareas con progreso
     - Documental; código (VoiceBlueprintPro)
     - NEW_CANDIDATE
     - Visión §6; R-33
   * - MP-08
     - Google Play exige AAB para apps nuevas; el formato de paquete y su contenido varían por canal
     - Documental
     - NEW_CANDIDATE
     - SUP-C12; SUP-C13
   * - MP-09
     - Windows distingue MSIX, paquete con ubicación externa y sin empaquetar; la identidad de paquete condiciona APIs; la firma de distribución directa requiere certificado de autoridad
     - Documental
     - NEW_CANDIDATE
     - SUP-C12; ADR-0026
   * - MP-10
     - Ninguna guía de la App Store menciona modelos de aprendizaje automático; no está cualificado si descargar pesos entra en 2.5.2
     - Documental
     - UNVERIFIED
     - R-35; UC-39
   * - MP-11
     - El aumento de memoria en iOS depende del modelo de dispositivo y no está garantizado
     - Documental; código (PocketPal AI)
     - EXTENDS_EXISTING
     - C09; R-39
   * - MP-12
     - Las referencias de IA móvil integran la inferencia de forma nativa aunque la interfaz sea multiplataforma (React Native con ``llama.rn``; LiteRT-LM por Maven)
     - Código
     - EXTENDS_EXISTING
     - Diseño, §18.9; investigación de inferencia
   * - MP-13
     - VoiceBlueprintPro muestra la estrategia de aplicaciones nativas con contrato común generado y equipos vinculados
     - Código y declaración
     - DEFERRED
     - ADR-0032, decisión 7
   * - MP-14
     - Monorepo, multirepo e híbrido observados con sus compromisos
     - Código
     - DEFERRED
     - Sin autoridad vigente (no se crean repositorios)
   * - MP-15
     - El ciclo de distribución de cada artefacto distinto de ffmpeg está pendiente; ADR-0038 y ADR-0039 no se extienden
     - Decisión aprobada leída
     - DEFERRED
     - ADR-0038; ADR-0039; UC-39; R-37
   * - MP-16
     - Páginas de 16 KB: AGP 8.5.1 y NDK r28 o superiores alinean por omisión; las ruedas de Electron Cash no se comprobaron
     - Documental
     - EXTENDS_EXISTING (precisión) y UNVERIFIED (ruedas)
     - SUP-C13; R-36
   * - MP-17
     - La documentación del README Android de Electron Cash (Python 3.8) contradice su ``Dockerfile`` (3.13.9)
     - Código y declaración
     - CONFLICT (interno de la referencia)
     - Ninguna de ehangor

14. Propuestas para autoridades compartidas
-------------------------------------------

Propuestas candidatas; ninguna se aplica en este documento.

- **Análisis de requisitos, §16.8:** precisar que Electron Cash fija Chaquopy ``17.0.0`` (no 17.2) con Python 3.13 y que su cadena iOS es histórica (MP-01, MP-02).
- **Diseño, §18.9:** registrar como alternativas por cualificar el Python oficial para Android y el ``Python.xcframework`` de CPython para iOS; añadir que en Android un servicio en primer plano largo tiene presupuesto limitado (MP-06) y que iOS 26 ofrece ``BGContinuedProcessingTask`` (MP-07).
- **Visión, §6:** la frase «en iOS … la ejecución en segundo plano no está garantizada» sigue siendo cierta; podría matizarse con el mecanismo de iOS 26, que no garantiza la terminación (MP-07). Requiere decisión del Responsable.
- **Lista de riesgos, R-33:** añadir los límites de 6 h para ``dataSync`` y ``mediaProcessing`` y la cuota de WorkManager en Android 16 (MP-06). **R-35:** añadir que las guías de la App Store no mencionan modelos y que la cuestión de los pesos descargados está sin cualificar (MP-10). **R-36:** añadir la precisión de AGP 8.5.1 y NDK r28 (MP-16).
- **SUP-C12:** incluir en el perfil por canal el formato del paquete (AAB, APK, MSIX, MSI o EXE, IPA, DMG o PKG) y la firma exigida (MP-08, MP-09).
- **ADR-0032:** sin cambios; si el Responsable quiere interpretar «motor único» como código o runtime comunes, declararlo y cualificarlo (MP-05).
- **Inventario de referencias:** añadir Chaquopy, Briefcase y CPython como documentación primaria con sus commits del §2.

15. Limitaciones y frontera de continuidad
------------------------------------------

**Limitaciones.** Análisis estático: ninguna cadena se construyó y ningún paquete se instaló. Las referencias adquiridas por otros agentes son clones superficiales y aquí solo se leyó su estructura. La documentación oficial se leyó mediante extracción automática de cada página (WebFetch); las citas son las devueltas por esa extracción. No se consultó documentación primaria de DEB, RPM, AppImage, MediaCodec, Metal, Core ML ni MLX. No se comprobó si Electron Cash publica AAB ni si sus ruedas están alineadas a 16 KB. No se investigó la versión actual de rubicon-objc.

**Investigación pendiente.**

- Experimento aislado de Python embebido en Android con Chaquopy 17.2 y con el Python oficial para Android, y en iOS con ``Python.xcframework``, para medir arranque, memoria, ruedas disponibles para yt-dlp y sus dependencias, y alineación de 16 KB (requiere autorización y, para iOS, un equipo con Xcode).
- Comprobar si WorkManager gestiona ``onTimeout`` de su servicio en primer plano en Android 15 y 16 (no documentado en la página leída).
- Cualificar con Apple si la descarga de pesos de modelos está permitida por la guía 2.5.2.
- Documentación primaria de Smart App Control frente a la firma (ADR-0026).
- Contrastar con la investigación de inferencia la matriz Runtime–Plataforma completa a partir del §9.6.
