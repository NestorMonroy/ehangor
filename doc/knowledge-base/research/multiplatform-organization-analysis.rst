.. _knowledge-base-research-multiplatform-organization-analysis:

=========================================================
Organización multiplataforma, construcción y distribución
=========================================================

:Responsabilidad: preservar la investigación de cómo organizan, integran, construyen y distribuyen aplicaciones multiplataforma las referencias externas (Electron Cash como referencia prioritaria), qué significa la decisión aprobada del motor único y qué alternativas y restricciones de construcción, empaquetado y distribución existen por plataforma, con la evidencia y la disposición de cada hallazgo para ehangor. No diseña la arquitectura técnica de ehangor, no selecciona tecnologías, no crea repositorios y no modifica decisiones aprobadas.
:Estado: investigación del 2026-11-29 (instrucción ehangor 1.4.1, Partes IX y X, §49 a §60). Análisis estático de código y configuración más documentación oficial primaria. No se compiló, instaló ni ejecutó ninguna referencia, ni se usó ningún dispositivo Android, iOS, Windows o macOS: ninguna afirmación de este documento es un resultado de ejecución. **Ampliado en la instrucción ehangor 1.4.2** (Parte XXII, §120 a §123; §94 y §95; preparación de D141-04), 2026-11-29: el §16 añade solo lo diferencial, también en análisis estático; los §1 a §15 se conservan como evidencia de la 1.4.1. **Ampliado en la instrucción ehangor 1.4.3** (§170 a §174), 2026-11-30: el §17 registra las restricciones por plataforma, la cláusula vigente de las App Store Review Guidelines y las capacidades viables; los §1 a §16 se conservan.
:Fuentes: referencias del §2 (repositorio, commit completo y profundidad); documentación oficial citada en cada tabla; investigación previa recuperada: :doc:`análisis de requisitos </requirements/requirements-analysis>` (§16.8, Electrum, Electron Cash y Chaquopy), :doc:`diseño, Parte 3 </architecture/target-architecture-and-evolution>` (§18.9, plataformas móviles), :doc:`inventario de referencias </knowledge-base/research/reference-inventory>`, :doc:`vlc-android y Android 17 </knowledge-base/research/vlc-android-android-17>` y :doc:`LibVLCSharp en Android y Android 17 </knowledge-base/research/libvlcsharp-android-17>`. En la 1.4.2, además: OGAM (``/tmp/ref141/OGAM``, ``25ed01f844eb7dbf1ff8cb2a267862e40e2b7b90``), SmolChat-Android (``/tmp/ref141/SmolChat-Android``, ``af1ad0a686a4fea8bd4d0f7bc05995a11c219fd3``), llama.rn (``/tmp/ref141/llama.rn``, ``a8b691b5be592ab540265f0d528d8f0c9ed7ce68``, disperso), :doc:`inferencia en dispositivo </knowledge-base/research/on-device-inference-analysis>` (§10) y :doc:`plan de continuidad </project-management/continuity-plan>` (§14.2, D141-04). El análisis detallado de OGAM y de SmolChat es de sus documentos propios (``off-grid-ai-analysis.rst`` y ``smolchat-android-analysis.rst``, en elaboración en esta misma ejecución); aquí solo se usa lo que toca a organización, construcción e integración.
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

**Corrección a la investigación previa.** El §16.8 cita «Chaquopy 17.2» como documentación consultada; el plugin que Electron Cash fija es ``com.chaquo.python:gradle:17.0.0`` (``android/build.gradle``, línea 12). Las dos afirmaciones son compatibles (una describe la documentación vigente, la otra la versión usada), pero no deben leerse como la misma versión. Disposición: EXTENDS_EXISTING sobre el §16.8.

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
     - ``17.0.0`` (``android/build.gradle``, línea 12), adoptado en ``a709ca2d2`` (2026-11-02, «Update android build for Python 3.13 with Chaquopy 17»)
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

16. Ampliación diferencial (instrucción 1.4.2, Parte XXII, §94 y §95)
---------------------------------------------------------------------

Método: el de la 1.4.2 (§15 y §16 de la instrucción). Categorías de evidencia: **Declarado**, **Inspeccionado** (ruta, línea, símbolo), **Cubierto por pruebas**, **Ejecutado**, **Evaluado**, **Propuesto**, **Restringido** y *inferencia del investigador*. Nada de esta sección es un resultado de ejecución.

16.1 Decisión vigente recuperada (§120)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

El §6.1 ya recuperó :doc:`ADR-0032 </architecture/decisions/adr-0032-reusable-engine-and-platform-capabilities>`. Se completa con los elementos que pide el §120, sin revocarla ni modificarla.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento
     - Contenido
     - Fuente
   * - Significado original
     - Aplicaciones para Windows (gráfica), Android e iOS «sin duplicar reglas ni reescribir el motor»: un modelo funcional, contratos públicos independientes de la presentación, un ensamblaje, capacidades por responsabilidad
     - ADR-0032, Contexto y Decisión 1 a 4
   * - Fundamento
     - Las reglas ya no dependen de la CLI, pero el ensamblaje, la observación, las consultas y las identidades sí (A-1, A-2, A-3, A-6); Python solo embebido en móvil; sin procesos en iOS
     - ADR-0032, Contexto
   * - Alcance
     - Contratos y ensamblaje del producto; no la tecnología gráfica, móvil ni de transporte (decisión 8)
     - ADR-0032, Decisión 8
   * - Restricciones
     - El proceso es un mecanismo de escritorio (decisión 5); ejecución local en Windows, sin alternativa elegida para móvil y sin servidor (decisión 7); viabilidad en iOS de UC-03, UC-04, UC-15, UC-21, UC-24 y UC-26 *no demostrada*
     - ADR-0032, Decisión 5 y 7; Consecuencias
   * - Autoridad
     - Aceptada (2026-11-26) por disposición del Responsable (instrucción 2.3.0)
     - ADR-0032, Estado
   * - Alternativas consideradas
     - Tres productos (rechazada); capas genéricas con PlatformAdapter (rechazada); cliente-servidor (rechazada por ahora); conservar componentes y separar lo que impide reutilizar (elegida)
     - ADR-0032, Opciones consideradas
   * - Elementos afectados
     - ADR-0001, ADR-0004, ADR-0008, ADR-0017 (relaciones declaradas); ADR-0033 (identidades); SUP-C09; R-46 (por la continuidad, D141-04)
     - ADR-0032, Relación; continuidad, §14.2

**Observación documental.** La decisión 1 dice «Los 26 casos de uso son únicos para todas las interfaces»; el modelo vigente tiene 41 archivos de caso de uso (UC-01 a UC-43 sin UC-12 ni UC-13). El sentido de la decisión (un modelo funcional único) no depende del número, pero la cifra está desactualizada. Disposición: CONFLICT documental menor; no se modifica la ADR (§120): se entrega como propuesta.

16.2 Interpretaciones del §121 frente a las nueve del §6.2
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Elemento (§121)
     - Interpretación equivalente del §6.2
     - ¿La contempla ADR-0032?
     - Evidencia diferencial de la 1.4.2
   * - Product Core (lógica funcional compartida)
     - Identidad funcional común
     - Sí (decisión 1)
     - OGAM comparte lógica entre su aplicación móvil y su escritorio mediante paquetes TypeScript ``@offgrid/*`` (``package.json``, 44-55); SmolChat la tiene en una sola aplicación Android (§16.4)
   * - Functional Contract (comportamiento equivalente)
     - Contratos equivalentes
     - Sí (decisión 2)
     - Sin novedad respecto de VoiceBlueprintPro (§6.2)
   * - Information Model (información interoperable)
     - Datos interoperables
     - Parcial (decisión 6; ADR-0033)
     - OGAM importa de ``@offgrid/models`` tipos de catálogo y residencia en 90 archivos (hallazgos del agente ``ogam-platform``); es un modelo de información compartido en código, no un formato de datos
   * - Source Code (código común)
     - Código fuente común
     - Implícita, no explícita
     - Las referencias de IA comparten código del **motor** (llama.cpp) pero cada una mantiene su propia copia (§16.5): ninguna comparte binarios
   * - Runtime (motor común)
     - Runtime común
     - No
     - OGAM usa a la vez llama.rn, whisper.rn y ExecuTorch (``package.json``, 71, 83 y 112): un producto con **varios** runtimes; un motor funcional único no exige un runtime único de IA
   * - Native Library (biblioteca compartida conceptualmente)
     - Bibliotecas comunes
     - No
     - llama.cpp como biblioteca común en SmolChat (submódulo), llama.rn (copia en ``vendor/``) y OGAM (fork publicado del binding)
   * - Binding (integración específica)
     - — (no estaba separada; incluida en «integraciones específicas»)
     - Sí, como capacidad por responsabilidad (decisión 4)
     - JNI en SmolChat (``smollm/src/main/cpp``), JSI en llama.rn (``cpp/jsi``), eventos .NET en LibVLCSharp
   * - Backend (procesamiento específico)
     - — (nueva)
     - No la trata (la ADR no menciona inferencia)
     - Variantes de CPU y backends por plataforma (documento de SmolChat; inferencia en dispositivo, §10.1)
   * - Execution Target (dispositivo o entorno)
     - Procesamiento compartido (en parte)
     - Decisión 7 (local en Windows; móvil abierto)
     - DC-28 «Destino de ejecución» es candidato en el modelo conceptual; equipos vinculados en el análisis de la ejecución en equipos vinculados de esta ejecución
   * - Build Artifact (binario específico de plataforma)
     - — (nueva)
     - No
     - §16.3: cada plataforma produce artefactos distintos aunque el código fuente sea el mismo
   * - — (del §6.2, sin equivalente en el §121)
     - Servicio común
     - Rechazado por ahora (opción 3)
     - SmolChat expone un servidor HTTP local (agente ``linked-devices``); no cambia la opción 3 de ehangor
   * - — (del §6.2, sin equivalente en el §121)
     - Integraciones específicas de plataforma
     - Sí (decisión 4)
     - Se desdobla en Binding y Backend en el §121

**Lectura.** El §121 separa tres elementos que el §6.2 no distinguía (Binding, Backend y Build Artifact) y no incluye dos que el §6.2 sí (servicio común y procesamiento compartido, este último parcialmente cubierto por Execution Target). Las dos afirmaciones del §121 están respaldadas por las referencias: un motor funcional único no implica un runtime único de IA (OGAM usa tres) y una biblioteca común en código fuente no implica el mismo binario (§16.3). La interpretación que ADR-0032 declara (identidad funcional, contratos, capacidades por responsabilidad) es compatible con todas las organizaciones observadas. Disposición: EXTENDS_EXISTING sobre el §6.2 y MP-05; D141-04.

16.3 Matriz de construcción por plataforma (§122)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Plataforma
     - Herramientas y artefactos
     - Observado en referencias
     - Nivel
   * - Android
     - Gradle, SDK, NDK, CMake, JNI; ``.so`` por ABI; AAR para bibliotecas; APK o AAB para la aplicación
     - SmolChat: NDK 27.2.12479018 (``smollm/build.gradle.kts``, 25), CMake con llama.cpp por ``add_subdirectory`` (``CMakeLists.txt``, 4-5), módulos Gradle no publicados; Gallery: ``litertlm-android`` 0.18.1 como artefacto Maven (``libs.versions.toml``, 23 y 80); vlc-android: libVLC como Maven (§2)
     - Inspeccionado
   * - iOS / iPadOS
     - Xcode, SDK, Clang, Swift, Objective-C++; XCFramework o *framework* firmado; IPA
     - llama.rn: ``ios/*.mm`` y podspec (``llama-rn.podspec``); OGAM: módulo nativo propio ``native/video`` con podspec; vlc-ios: VLCKit por SPM (§2); VoiceBlueprintPro: XCFrameworks (§9.5)
     - Inspeccionado
   * - Windows
     - MSVC o MinGW, CMake; DLL, EXE; instalador o MSIX
     - ehangor: build de FFmpeg ``win64-lgpl-shared`` con DLL (ADR-0018, ADR-0039); Electron Cash: MinGW en Linux (§3.6); LibVLCSharp: LibVLC por NuGet (``README.md``, 100-120)
     - Inspeccionado
   * - Linux
     - GCC o Clang, CMake; ``.so``; AppImage, Flatpak, Snap, DEB, RPM
     - Electron Cash: AppImage (§9.2); VoiceBlueprintPro: Snap
     - Inspeccionado
   * - macOS
     - Xcode, Clang; DYLIB, *framework*; APP, DMG, PKG con firma y notarización
     - Gallery publica un DMG para macOS (``README.md``, 15-17) cuya fuente no está en el repositorio (§16.4); Electron Cash: DMG (§9.3)
     - Declarado; Inspeccionado

.. list-table:: Qué puede compartirse
   :header-rows: 1
   :widths: auto

   * - Nivel
     - ¿Compartible entre plataformas?
     - Evidencia
   * - Código fuente del motor (C/C++)
     - Sí en Android e iOS: cada referencia lo integra en su cadena (Inspeccionado: SmolChat, llama.rn); en Windows por VoiceBlueprintPro (Inspeccionado). Linux y macOS: **no verificado** en las referencias; Declarado por llama.cpp (``docs/build.md``, líneas 108 y 156, en ``0ec4027``); VoiceBlueprintPro declara macOS y Linux «no mantenidos» y Off Grid AI Desktop fija binarios precompilados de llama.cpp ``b12810`` para Linux y Windows (``resources/engine-pins.json``), sin compilarlos. Única ejecución propia: llama.cpp ``918fe46`` compilado y ejecutado en Linux x86_64 (Ubuntu 24.04) en la campaña de Qwen3-ASR (:doc:`voz </knowledge-base/research/speech-processing-analysis>`, §11.8; ``qwen3-asr-cpu-transcription.json``), que no es una referencia ni una cadena de producto. macOS: sin evidencia propia. *Corregido por QA142-S-03;* antes: «Sí: llama.cpp compila en las cinco (cada referencia lo integra en su cadena)»
     - SmolChat, llama.rn, VoiceBlueprintPro (Inspeccionado); :doc:`VoiceBlueprintPro </knowledge-base/research/voiceblueprintpro-analysis>`, §1 y §2 (plataformas); :doc:`Off Grid AI, §4 </knowledge-base/research/off-grid-ai-analysis>` (*pins* del escritorio, Declarado)
   * - Código de producto (lógica y contratos)
     - Sí, en el mismo lenguaje o detrás de un contrato: TypeScript en OGAM, Python en Electron Cash, especificación común en VoiceBlueprintPro
     - §3, §7; ``@offgrid/*`` (Inspeccionado)
   * - Configuración de construcción
     - Parcialmente: CMake es común (``CMakeLists.txt`` de llama.cpp), pero Gradle, Xcode y los empaquetadores de escritorio son propios de cada plataforma
     - SmolChat ``CMakeLists.txt`` dentro de Gradle; llama.rn ``scripts/build-android.sh`` y ``build-ios.sh`` (Inspeccionado)
   * - Binarios
     - **No**: ``.so`` por ABI y variantes de CPU (Android), XCFramework con *slices* de dispositivo y simulador (iOS), DLL (Windows); un binario no se reutiliza en otra plataforma
     - §9.6; inferencia en dispositivo, §10.1 (Inspeccionado)
   * - Aplicación
     - Parcialmente: con un framework multiplataforma de interfaz (React Native en OGAM y PocketPal) se comparte la interfaz entre Android e iOS, no con escritorio; OGAM tiene escritorio en otro repositorio (Electron, AGPL-3.0, agente ``ogam-platform``)
     - Inspeccionado
   * - Distribución
     - No: cada canal tiene su paquete, firma y reglas (§9, §10; MP-08, MP-09)
     - Documental (1.4.1)

**Lectura.** La disponibilidad de una cadena de construcción para una plataforma no demuestra portabilidad funcional (§122): que llama.cpp compile en iOS no dice nada de si un caso de uso concreto es viable allí (ADR-0032 deja UC-03, UC-04, UC-15, UC-21, UC-24 y UC-26 *no demostrados* en iOS por razones ajenas a la compilación). Lo único compartible en todas las referencias es **código fuente y contratos**; los binarios y la distribución son siempre por plataforma. Disposición: EXTENDS_EXISTING (§9.6, MP-12).

16.4 Organización de repositorios (§123)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Referencia
     - Forma
     - Paquetes compartidos y publicación
     - Dependencias privadas
     - Reproducibilidad y versionado
   * - Electron Cash
     - Monorepo (núcleo, escritorio, Android, iOS)
     - Sin paquetes: inclusión por ruta (Gradle ``../..``)
     - Ninguna
     - Construcción reproducible en contenedores y requisitos con hash (§3.6)
   * - OGAM
     - **Híbrido**: repositorio público de la aplicación móvil + repositorio hermano ``shared`` (12 paquetes por ``file:../shared/packages/*``, ``package.json``, 44-55) + submódulo ``pro`` (``.gitmodules``) + escritorio en otro repositorio
     - Paquetes internos sin publicar (``file:``); binding de llama.cpp como fork **publicado** en npm (``"llama.rn": "npm:@ogai/llama.rn@0.13.0-b12722"``, ``package.json``, 71)
     - ``pro`` y ``shared`` no accesibles sin credenciales (agente ``ogam-platform``)
     - La publicación fija ``pro`` por commit (``git rev-parse HEAD:pro``) pero toma ``shared`` de ``main`` (``release.yml``, 32-43; ``release-ios.yml``, 45); solo la UAT registra el commit de ``shared`` (``uat-dev.yml``, 76). Inferencia: una publicación no se puede reconstruir solo desde el repositorio público
   * - SmolChat-Android
     - Monorepo Gradle: ``:app``, ``:smollm``, ``:hf-model-hub-api``, ``:smolvectordb`` (``settings.gradle.kts``)
     - Módulos como dependencias de proyecto (``app/build.gradle.kts``, 95-96); sin publicación (búsqueda de ``maven-publish`` en ``*.kts``: 0)
     - Ninguna; llama.cpp y cpu_features como submódulos públicos fijados por commit
     - Versionado por el commit del submódulo (agente ``smolchat-native``)
   * - VoiceBlueprintPro
     - Monorepo políglota (Python, Electron, Kotlin, Swift, nativo)
     - Contrato y catálogos generados en ``mobile/contract``; fijaciones de motores en ``mobile/native/pins.json``
     - Ninguna observada
     - Fijaciones con suma de comprobación, fallo cerrado (§10)
   * - PocketPal AI
     - Repositorio único de aplicación React Native
     - Ninguno propio; consume ``llama.rn`` 0.13.0-rc.11 y ``whisper.rn`` 0.7.4 publicados (``package.json``, 62 y 104) con **parches locales** por ``patch-package`` (``patches/llama.rn+0.13.0-rc.11.patch``, ``whisper.rn+0.7.4.patch``, ``onnxruntime-react-native+1.24.3.patch``)
     - Ninguna
     - Versión de la dependencia más parche versionado en el repositorio
   * - Google AI Edge Gallery
     - Repositorio con la aplicación Android (``Android/src``, módulo ``:app``) y listas de modelos (``model_allowlist.json``)
     - Runtime como artefacto Maven de terceros (LiteRT-LM, MediaPipe)
     - Las aplicaciones de iOS y macOS se distribuyen (``README.md``, 15-17 y 61) pero su código no está en el repositorio (inferencia por la estructura)
     - Versión del artefacto en ``libs.versions.toml``
   * - llama.rn (binding)
     - Repositorio de la biblioteca
     - Copia parcheada de llama.cpp en ``vendor/`` «committed as-is (vendored + patched by scripts/sync-vendor.sh)» (``scripts/bootstrap.sh``, 14-16); publicada en npm (MIT)
     - Ninguna
     - Cada versión del binding fija una instantánea del motor

.. list-table:: Criterios (§123) sobre lo observado
   :header-rows: 1
   :widths: auto

   * - Criterio
     - Observación
   * - Monorepo, multirepo, híbrido
     - Monorepo: Electron Cash, SmolChat, VoiceBlueprintPro, PocketPal. Multirepo: VLC (§8). Híbrido: OGAM (público + privado + hermano) y Gallery (fuente pública parcial)
   * - Paquetes compartidos y bibliotecas reutilizables
     - Por ruta (Electron Cash, SmolChat, OGAM ``file:``) o por artefacto publicado (libVLC, LiteRT-LM, llama.rn)
   * - Publicación independiente de artefactos
     - Solo los bindings y runtimes se publican (llama.rn, ``@ogai/llama.rn``, LiteRT-LM, libVLC); las bibliotecas internas de las aplicaciones no
   * - Dependencias privadas
     - OGAM: la construcción pública no es independiente sin ``shared`` (sin sustituto), aunque ``pro`` tiene uno (agente ``ogam-platform``)
   * - Reproducibilidad
     - Fijación por commit o hash (SmolChat, VoiceBlueprintPro, Electron Cash) frente a rama móvil (OGAM ``shared-ref: main``)
   * - Versionado
     - Cuatro formas de poseer la copia del motor: submódulo (SmolChat), copia parcheada dentro del binding (llama.rn), fork publicado del binding (OGAM), parche sobre el binding publicado (PocketPal). Todas obligan a seguir los cambios del motor por su cuenta
   * - Compatibilidad y complejidad operativa
     - Mayor en el híbrido: OGAM necesita credenciales para ``pro`` y ``shared`` y coordinación de tres o cuatro repositorios en CI (``ci.yml``, ``release.yml``)

**Condición vigente de ehangor (sin cambio).** No se crean repositorios del producto (§5 de la instrucción) y la organización de una referencia no es una decisión. Lo que aporta la 1.4.2 es que la reproducibilidad de una publicación depende de **fijar por commit todas las piezas**, incluidas las privadas o hermanas, y que la propiedad de una copia parcheada del motor es un coste de mantenimiento con cualquier organización. Disposición: DEFERRED (MP-14), con EXTENDS_EXISTING por la evidencia nueva.

16.5 Alternativas de integración de inferencia (§94)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La :doc:`investigación de inferencia </knowledge-base/research/on-device-inference-analysis>` ya compara la integración por runtime (§10.1) y por modalidad —biblioteca, proceso, servicio, equipo vinculado, servidor— (§10.2). Aquí se evalúan las siete **cadenas** del §94 con los doce criterios, sin repetir aquellas tablas. Ninguna se selecciona, y ninguna se valora por su lenguaje: lo que cambia entre ellas es la frontera entre la aplicación y el motor.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Cadena
     - Portabilidad y compatibilidad
     - Rendimiento
     - Costo de integración y mantenimiento
     - Dependencias y licenciamiento
     - Aislamiento, ciclo de vida y seguridad
     - Pruebas y distribución
     - Evidencia
   * - 1. Kotlin–JNI–llama.cpp
     - Solo Android; el JNI se reescribe por plataforma
     - Llamada directa; variantes de CPU por ABI (inferencia en dispositivo, §10.1)
     - JNI propio por runtime; seguimiento del motor por submódulo
     - llama.cpp MIT; NDK
     - En el proceso de la aplicación: un fallo nativo la termina (INF-RT-3); cancelación cooperativa
     - Pruebas instrumentadas en dispositivo; ``.so`` por ABI alineados a 16 KB (R-36)
     - SmolChat ``smollm`` (Inspeccionado); llama.android (§10.1)
   * - 2. React Native–llama.rn–llama.cpp
     - Android e iOS con una interfaz; no escritorio
     - JSI sin serialización por puente (``cpp/jsi``); el motor es el mismo
     - El binding posee una copia parcheada del motor; las aplicaciones lo parchean o lo bifurcan (PocketPal, OGAM)
     - MIT (llama.rn, llama.cpp); tercer lenguaje entre interfaz y motor
     - En el proceso; ciclo de vida del binding
     - Pruebas por plataforma; el binding fija la versión del motor
     - llama.rn, PocketPal, OGAM (Inspeccionado)
   * - 3. Swift–C/C++–runtime
     - Solo plataformas Apple; C como ABI estable (``include/llama.h``)
     - Directa; Metal disponible
     - Capa Swift o *shim* C propio (VoiceBlueprintPro ``VSNative``)
     - XCFramework firmado; licencias por componente
     - En el proceso; iOS sin subprocesos (R-31)
     - Xcode completo para validar; *slices* de dispositivo y simulador
     - llama.swiftui (§10.1); VoiceBlueprintPro (§9.5)
   * - 4. Python–binding–runtime
     - Escritorio directo; en móvil solo con Python embebido (Chaquopy; ``Python.xcframework``) y ruedas binarias por plataforma
     - Directa tras el binding; GIL compartido con la interfaz en móvil (§3.3)
     - El binding y sus ruedas deben existir para cada plataforma y ABI; en Android, ``pip --only-binary`` (§3.4)
     - Licencia del binding y del motor
     - En el proceso; en escritorio, el pool de procesos de ehangor aísla (ADR-0008, ADR-0034)
     - Ruedas por plataforma; en iOS cada módulo binario como *framework* (§9.5)
     - Electron Cash (``ctypes`` sobre ``libsecp256k1``, §9.6); diseño §18.9
   * - 5. Aplicación–API local–servidor
     - Portable si el servidor existe en la plataforma; en iOS sin procesos solo dentro del proceso
     - Serialización y red local
     - Contrato de red que mantener
     - Licencia del servidor
     - Aislamiento por proceso en escritorio; puerto local que autenticar
     - Pruebas de contrato; distribución del servidor como otro artefacto
     - SmolChat (servidor HTTP, agente ``linked-devices``); ``llama serve`` (§10.2); ADR-0032 opción 3 rechazada por ahora
   * - 6. Aplicación–equipo vinculado–runtime
     - El cliente no ejecuta el modelo; depende del otro equipo
     - Transferencia de entradas y resultados
     - Emparejamiento, autorización, disponibilidad
     - Las del equipo
     - Aislamiento total del cliente; riesgo de transferencia no autorizada (R-49)
     - Pruebas de dos equipos
     - VoiceBlueprintPro (§7); OGAM Personal Mesh (agente ``linked-devices``)
   * - 7. Integraciones nativas específicas de modelos
     - Por runtime y plataforma (``litertlm-android``, whisper.rn, ExecuTorch)
     - Optimizadas por el proveedor (NPU, GPU) sin cualificar en ehangor
     - Una integración por familia de modelos; sin contrato común entre runtimes (§10.1)
     - Artefacto binario de terceros y su calendario (R-50)
     - En el proceso
     - Artefactos publicados; ``minSdk`` impuestos (Gallery 31)
     - Gallery, OGAM, PocketPal (Inspeccionado)

**Lectura.** En las siete cadenas el motor es código nativo; la diferencia es dónde termina el producto y empieza el motor, y quién mantiene la copia del motor. Las cadenas 1 a 4 y 7 ejecutan en el proceso de la aplicación (sin aislamiento de fallos nativos); la 5 y la 6 aíslan a cambio de un contrato de red y de seguridad. Ninguna cubre las cinco plataformas con un mismo binario (§16.3). Para ehangor esto refuerza R-46 (un contrato de capacidad independiente del runtime) y la decisión 4 de ADR-0032 (capacidades por responsabilidad), sin elegir cadena. Disposición: EXTENDS_EXISTING (inferencia en dispositivo, §10; R-46; D141-04).

16.6 Separación de responsabilidades (§95)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Clasificación de responsabilidades para analizar referencias y alternativas. **No es un diagrama de componentes ni una arquitectura aprobada**: no asigna paquetes, no define interfaces y no implica que cada fila sea un componente de ehangor.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Responsabilidad
     - Qué incluye
     - Ejemplo en las referencias
     - Autoridad vigente de ehangor
   * - Product Core
     - Reglas, casos de uso, contratos funcionales
     - ``electroncash/``; paquetes ``@offgrid/*`` de lógica
     - ADR-0032, decisiones 1 y 2
   * - Application
     - Presentación e interacción por plataforma
     - Aplicación React Native de OGAM; ``:app`` de SmolChat
     - Visión, §9 (CLI primero; GUI diferidas)
   * - Platform Integration
     - Almacenamiento, permisos, segundo plano, notificaciones por plataforma
     - Servicios en primer plano y WorkManager (§9.4)
     - ADR-0032, decisión 4; SUP-C09
   * - Native Binding
     - Paso entre el lenguaje de la aplicación y el motor (JNI, JSI, Swift–C, ``ctypes``)
     - ``smollm`` (JNI), llama.rn (JSI), LibVLCSharp (.NET)
     - Sin autoridad propia (diseño §18.9, alternativas por cualificar)
   * - Runtime
     - Motor que ejecuta modelos o medios (llama.cpp, whisper.cpp, libVLC, FFmpeg)
     - llama.cpp en SmolChat y llama.rn
     - R-46; ADR-0018, ADR-0039 (solo FFmpeg)
   * - Hardware Backend
     - Implementación de cómputo del runtime (CPU con variantes, GPU, NPU)
     - Variantes de CPU de SmolChat; Hexagon en llama.rn (``scripts/build-hexagon-htp.sh``)
     - Inferencia en dispositivo, §5 y §8
   * - Model
     - Pesos, configuración y su licencia
     - Catálogos de OGAM (``@offgrid/models``); ``model_allowlist.json`` de Gallery
     - UC-39; R-37
   * - Resource Management
     - Memoria, residencia, concurrencia y admisión
     - Documento de OGAM (agente ``ogam-resources``)
     - C09; reconsideración de recursos de esta ejecución
   * - Build & Distribution
     - Cadenas, artefactos, firma, canales
     - §16.3 y §16.4
     - ADR-0003, ADR-0038, ADR-0039; SUP-C12

Disposición: EXTENDS_EXISTING (§5 de este documento, que separaba cuatro perspectivas; ahora nueve responsabilidades).

16.7 Hallazgos de la 1.4.2
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - ID
     - Hallazgo
     - Evidencia
     - Disposición
     - Autoridad afectada
   * - MP-18
     - ADR-0032 (decisión 1) cita 26 casos de uso; el modelo vigente tiene 41
     - Inspeccionado
     - CONFLICT documental menor (sin modificar la ADR)
     - ADR-0032
   * - MP-19
     - El §121 separa Binding, Backend y Build Artifact, que el §6.2 no distinguía; ADR-0032 contempla Binding como capacidad por responsabilidad y no trata Backend ni Build Artifact
     - Evaluado (§16.2)
     - EXTENDS_EXISTING
     - §6.2; MP-05; D141-04
   * - MP-20
     - Un producto observado usa tres runtimes de IA a la vez (OGAM: llama.rn, whisper.rn, ExecuTorch): motor funcional único no implica runtime único
     - Inspeccionado (``package.json``, 71, 83, 112)
     - EXTENDS_EXISTING
     - ADR-0032 (interpretación); R-46
   * - MP-21
     - Solo código fuente y contratos se comparten entre plataformas en todas las referencias; binarios, aplicación (salvo móvil con RN) y distribución son por plataforma
     - Evaluado (§16.3)
     - EXTENDS_EXISTING
     - §9.6; MP-12
   * - MP-22
     - OGAM publica fijando ``pro`` por commit y ``shared`` en ``main``; la publicación no se reconstruye desde el repositorio público
     - Inspeccionado (``release.yml``, 32-43; ``release-ios.yml``, 45); inferencia
     - EXTENDS_EXISTING
     - MP-14 (criterio de reproducibilidad)
   * - MP-23
     - Cuatro formas de poseer la copia del motor (submódulo, copia parcheada en el binding, fork publicado, parche local) con el mismo coste de seguimiento
     - Inspeccionado (§16.4)
     - NEW_CANDIDATE (criterio de evaluación de runtimes)
     - R-46; R-50
   * - MP-24
     - Gallery distribuye aplicaciones de iOS y macOS cuyo código no está en su repositorio
     - Declarado (README); inferencia por la estructura
     - NOT_APPLICABLE (dato de la referencia)
     - —
   * - MP-25
     - Las siete cadenas del §94 integran código nativo; difieren en la frontera con el producto, el aislamiento y quién mantiene el motor
     - Evaluado (§16.5)
     - EXTENDS_EXISTING
     - Inferencia en dispositivo, §10; R-46; D141-04

16.8 Propuestas y limitaciones
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

No se modificó ninguna autoridad compartida. Propuestas a la coordinación: insumo de D141-04 con el contraste del §16.2 (mantener la interpretación declarada; Binding, Backend y Build Artifact como dimensiones por plataforma); nota en ADR-0032 sobre la cifra de 26 casos de uso, si el Responsable lo autoriza (MP-18); criterio «propiedad de la copia del motor» en R-46 o R-50 (MP-23).

**Limitaciones.** Análisis estático; llama.rn y Gallery son clones superficiales o dispersos; ``shared`` y ``pro`` de OGAM no son accesibles; no se compiló ninguna cadena ni se comprobó ningún artefacto.

.. _knowledge-base-research-multiplatform-organization-analysis-platform-constraints:

17. Restricciones por plataforma y capacidades viables (instrucción 1.4.3, §170 a §174)
---------------------------------------------------------------------------------------

:Fecha: 2026-11-30 (actividad ``architecture-revalidation``).
:Método: reutiliza lo documentado en los §9 y §16 y en la :doc:`lista de riesgos </project-management/risk-list>` (R-34, R-35); la única consulta nueva es la de las App Store Review Guidelines (§17.2). Análisis documental y estático: nada se compiló ni se ejecutó en ninguna plataforma, y ninguna celda es un resultado de ejecución salvo donde se cita uno.
:Alcance: viabilidad, no selección (§170). No se impone paridad tecnológica ni funcional entre plataformas, no se elige plataforma, tecnología ni topología, y no se modifica ningún ADR.

17.1 Restricciones por dimensión
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Dimensión
     - Windows
     - Linux
     - macOS
     - Android
     - iOS e iPadOS
   * - Compatibilidad técnica
     - Realización actual en x64; ARM64 fuera por un dato de 2026-11 sobre ``deno`` (ADR-0004; §9.1)
     - Plataforma de desarrollo y pruebas x86_64 (``pyproject.toml``, ``[tool.uv] environments``); soporte no decidido (SUP-C06)
     - No objetivo; ADR-0039 aplica la regla XDG y la build de ffmpeg es ``win64``
     - Python solo embebido; Chaquopy sin ``multiprocessing``; procesos posibles pero no soportados oficialmente (§9.4, §9.6)
     - Python solo embebido (``Python.xcframework``); sin subprocesos ni IPC (§9.5, §9.6): ni el pool, ni ffmpeg ni deno como procesos
   * - Recursos
     - Usuario con recursos mínimos; concurrencia útil 1–2 (ADR-0008)
     - —
     - —
     - El sistema mata procesos por memoria; estado térmico y batería (§9.4)
     - Jetsam; ``increased-memory-limit`` solo en algunos modelos (§9.5)
   * - Construcción
     - Sin código nativo propio; uv y ruedas (§9.1)
     - AppImage, Flatpak, Snap diferidos (§9.2)
     - Firma con *hardened runtime* y notarización (§9.3)
     - NDK y alineación de 16 KB para ``.so``; AAB (§9.4)
     - Xcode, *frameworks* por módulo binario (§9.5)
   * - Distribución
     - Clon y ``uv sync``; MSIX o instalador sin empaquetar por decidir; Smart App Control (ADR-0026)
     - Diferida
     - Developer ID y notarización fuera de la Mac App Store (§9.3)
     - Google Play: propiedad intelectual (R-34) y prohibición de descargar código ejecutable (R-35)
     - App Store: guías 5.2.3, 5.2.2 y 2.5.2 (§17.2)
   * - Licencias
     - Build LGPL v3 o posterior verificada contra su manifiesto; adecuación comercial no cualificada (ADR-0038)
     - ffmpeg del ``PATH`` sin validar
     - —
     - Inclusión de bibliotecas o ejecutables FFmpeg en el paquete no evaluada
     - Sin procesos, FFmpeg solo podría enlazarse; la separación de licencia de ADR-0007 se apoya en invocarlo como programa (evaluación, MP-27)
   * - Seguridad
     - Binarios sin firma bloqueados por Smart App Control (ADR-0026)
     - *Sandbox* de Flatpak afectaría a la ubicación de datos (§9.2)
     - *Hardened runtime* (§9.3)
     - Acceso a archivos por URI con permiso persistente (ADR-0033)
     - *Sandbox*; acceso a documentos con *bookmark* (ADR-0033)
   * - Operación
     - Terminación del árbol con Job Objects (ADR-0029)
     - El árbol POSIX no muere con el proceso principal (ADR-0029, T34)
     - —
     - Servicios en primer plano con cuota (6 h cada 24 h para ``dataSync`` y ``mediaProcessing``, §9.4)
     - ``BGProcessingTask`` y ``BGContinuedProcessingTask`` (iOS 26), con terminación posible (§9.5)
   * - Experiencia del usuario
     - CLI; GUI diferida (H2)
     - CLI
     - —
     - Sin tecnología elegida (ADR-0032, decisión 8)
     - Sin tecnología elegida
   * - Cualificación
     - Ninguna evidencia de ehangor en Windows; predecesor con campaña T42 incompleta
     - Suite ejecutada en Linux (entorno de desarrollo)
     - Ninguna
     - Ninguna
     - Viabilidad de UC-03, UC-04, UC-15, UC-21, UC-24 y UC-26 *no demostrada* (ADR-0032)

17.2 Caso yt-dlp e iOS (§171)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Fuente consultada:** Apple, «App Review Guidelines» (``https://developer.apple.com/app-store/review/guidelines/``), consultada el 2026-11-30; la página muestra «Last Updated: October 16, 2026». Evidencia documental; la interpretación de la tabla es evaluación de esta investigación, no de Apple.

**Guía 5.2.3, Audio/Video Downloading (texto literal):** «Apps should not facilitate illegal file sharing or include the ability to save, convert, or download media from third-party sources (such as Apple Music, YouTube, SoundCloud, Vimeo, etc.) without explicit authorization from those sources. Streaming of audio/video content may also violate Terms of Use, so be sure to check before your app accesses those services. Authorization must be provided upon request.»

**Guía 5.2.2, Third-Party Sites/Services (texto literal):** «If your app uses, accesses, monetizes access to, or displays content from a third-party service, ensure that you are specifically permitted to do so under the service's terms of use. Authorization must be provided upon request.»

**Guía 2.5.2 (relacionada, texto literal parcial):** «[Apps] may not download, install, or execute code which introduces or changes features or functionality of the app, including other apps.»

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Dimensión
     - Lo que dice la guía
     - Evaluación para ehangor
   * - Comportamiento
     - Restringe la capacidad de guardar, convertir o descargar medios de fuentes de terceros, y la de facilitar la compartición ilegal
     - Se evalúa la función que ofrece la app, no la biblioteca que la realiza: la guía no nombra yt-dlp ni lo exime
   * - Derechos
     - La condición es la autorización explícita de la fuente, aportable si se pide
     - Contenido propio del usuario o de fuentes que lo autorizan explícitamente no es el caso excluido; quien lo publique debe poder demostrar la autorización
   * - Fuente
     - Ejemplos: Apple Music, YouTube, SoundCloud, Vimeo
     - Sin autorización de esas fuentes, guardar sus medios queda fuera de lo admisible en este canal
   * - Canal
     - Regla de revisión de la App Store
     - Restringe la distribución por la App Store, no la técnica del sistema. Otros canales de iOS no se investigaron y no se proponen para evitar la regla
   * - Ejecución (técnica, no de la guía)
     - —
     - Aun con autorización, la realización actual necesita procesos (deno, ffmpeg) que iOS no admite (§9.5): ya lo registra ADR-0032

Lo que no se concluye: que yt-dlp esté prohibido por nombre, en iOS o en otras plataformas; que toda adquisición sea inadmisible en iOS; ni cómo aplica Apple la guía en revisiones concretas (no se leyeron casos de rechazo). Ningún mecanismo de elusión se considera. Registro de la consulta: ``.agents/workspace/architecture-revalidation/findings/apple-distribution-clause.md``.

17.3 Capacidades por plataforma (§172)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Viabilidad bajo condiciones, no funcionalidad aprobada. «Sin restricción identificada» significa que esta investigación no encontró una restricción de distribución o de ejecución que la impida; no significa que esté cualificada ni implementada.

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Actividad
     - Windows
     - Linux y macOS
     - Android
     - iOS e iPadOS
   * - Importar archivos del usuario
     - Sin restricción identificada
     - Sin restricción identificada
     - Sin restricción identificada; acceso por URI (ADR-0033)
     - Sin restricción identificada; acceso con *bookmark* (ADR-0033)
   * - Consultar resultados y organizar
     - Realizado para la cola (UC-08, UC-09, CLI)
     - Igual en Linux (entorno de pruebas)
     - Sin restricción identificada
     - Sin restricción identificada
   * - Reproducir
     - Sin restricción identificada (investigación multimedia)
     - Sin restricción identificada
     - Sin restricción identificada
     - Sin restricción identificada
   * - Transcribir y traducir
     - Condicionada por recursos e inferencia (investigaciones de inferencia)
     - Igual
     - Condicionada por memoria, térmica y cuota de ejecución (§17.1)
     - Condicionada por memoria y ejecución en segundo plano (§17.1)
   * - Obtener contenido autorizado
     - Realizado para descargas por URL con yt-dlp
     - Igual en Linux
     - Condicionada por R-34 y por la ejecución de procesos (§9.4)
     - Admisible en la App Store solo con autorización explícita de la fuente (5.2.3); técnicamente condicionada por la ausencia de procesos
   * - Descargar medios de fuentes de terceros sin autorización explícita
     - Sin regla de canal identificada en esta investigación; sujeta a los derechos sobre el contenido y a las condiciones de uso de la fuente; sin evasión de controles (BR-12)
     - Igual
     - Restringida en Google Play (R-34)
     - No admisible en la App Store (5.2.3)
   * - Consumir productos previamente generados
     - Sin restricción identificada
     - Sin restricción identificada
     - Sin restricción identificada
     - Sin restricción identificada

Una restricción concreta no elimina la utilidad de ehangor en una plataforma: en iOS siguen siendo candidatas todas las actividades salvo la descarga sin autorización.

17.4 FFmpeg (§174)
~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Papel
     - Situación actual
     - Lo decidido
   * - Herramienta de investigación
     - Experimentos de multiplexación multilingüe (``.agents/workspace/multilingual-muxing/``) y accesorios de prueba que generan medios
     - Nada: es medio de investigación
   * - Dependencia de la implementación existente
     - yt-dlp invoca ``ffmpeg`` y ``ffprobe`` para unir formatos, cambiar de contenedor y extraer audio (ADR-0005, contexto; ``media_extraction/yt_dlp_parameters.py``)
     - Localización y verificación (ADR-0006)
   * - Bibliotecas nativas
     - Las DLL de la build (``avcodec`` y otras) solo las carga ``ffmpeg.exe``; ehangor no enlaza ninguna
     - Nada
   * - Ejecutables
     - ``ffmpeg.exe`` y ``ffprobe.exe`` de la build ``win64-lgpl-shared``
     - ADR-0018 (build), ADR-0038 (fuera del repositorio), ADR-0039 (ubicación)
   * - Artefactos de distribución
     - Zip fechado verificado contra ``third_party/ffmpeg/SOURCE.md``; build en los datos del usuario
     - Solo para Windows x64
   * - Operaciones multimedia requeridas
     - Hoy: unir, cambiar de contenedor, extraer audio sin recodificar video. Candidatas de la visión (multiplexar pistas y subtítulos, preparar audio para transcripción) sin cualificar
     - Nada

No se incorporan binarios a ``vendor/`` (ADR-0038) y no se selecciona una estrategia para las demás plataformas.

17.5 Modalidades de ejecución y analogía de recursos (§112, §122, §173)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Modalidades (§112, §173).** Se mantienen como alternativas, sin topología universal: procesamiento en el mismo dispositivo, en otro dispositivo autorizado, mediante servidor y uso de resultados ya generados. «Doblaje solo en servidor» y «local donde sea viable, servidor para tareas pesadas» no son decisiones aprobadas. ADR-0034 solo evalúa la ejecución local de descargas (auditoría de ADR, ``REVALIDATE``). **Tensión registrada, sin resolver:** ADR-0032 (aceptada) dice en su decisión 7 «No se construye un servidor» y rechaza «por ahora» la opción cliente-servidor; ambas se formularon para la ejecución del motor de la cola (instrucción 2.3.0; :doc:`arquitectura objetivo </architecture/target-architecture-and-evolution>`, §7.4) y su texto no delimita si alcanzan al procesamiento. D-28, posterior y pendiente, mantiene abiertas las modalidades local, remota, del proveedor del Usuario e híbrida. Delimitar ese alcance es la decisión reservada R-A5 de la auditoría de ADR; esta sección no aprueba ni excluye ninguna modalidad.
- **Analogía con sistemas incrustados (§122).** Sirve para leer las restricciones de §17.1 (memoria, energía, térmica, interrupción por el sistema), no para equiparar una aplicación móvil con un sistema incrustado. La reproducción tiene requisitos de tiempo real; la adquisición, la transcripción y la traducción son diferibles y pueden interrumpirse y reanudarse (como hoy la descarga, ADR-0010).
- **Patrones (§121).** Esta sección no adopta ningún mecanismo (Model Residency, Global FIFO lock, Native Lane, Engine Packs, Model Routing, JNI, Ktor, Chain of Responsibility): ninguno se ha evaluado aquí con problema, contexto, consecuencias y alternativas.

17.6 Hallazgos de la 1.4.3
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: auto

   * - Id
     - Hallazgo
     - Evidencia
     - Disposición
     - Relación
   * - MP-26
     - La página de las App Store Review Guidelines muestra fecha de versión («Last Updated: October 16, 2026»); la fila de fuentes del análisis de requisitos dice que no la muestra. El contenido de 5.2.3 coincide con el resumen de R-34
     - Documental (consulta del 2026-11-30)
     - EXTENDS_EXISTING
     - R-34; análisis de requisitos, tabla de fuentes
   * - MP-27
     - La separación de licencia de ADR-0007 depende de invocar ffmpeg como programa externo; en plataformas sin procesos solo cabría enlazar bibliotecas, lo que obliga a revisar el análisis de licencias
     - Inspeccionado (ADR-0007, consecuencias); documental (§9.5); inferencia del investigador
     - NEW_CANDIDATE
     - ADR-0007; ADR-0038 (adecuación comercial pendiente)
   * - MP-28
     - La restricción de iOS para yt-dlp es de canal (5.2.3, autorización de la fuente) y de ejecución (sin procesos), no nominal
     - Documental; Inspeccionado (§9.5, ADR-0032)
     - EXTENDS_EXISTING
     - R-34; ADR-0032
