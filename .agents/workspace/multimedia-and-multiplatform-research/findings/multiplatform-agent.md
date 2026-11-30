# Hallazgos — agente multiplatform (ehangor 1.4.1, Partes IX–X)

Worktree: /tmp/w141-multiplatform, rama ws/multiplatform desde research/multimedia-and-local-inference (37c76d4).
Producto previsto: doc/knowledge-base/research/multiplatform-organization-analysis.rst

## Estado
- [x] Contexto leído (research.md, common.md, instrucción §5, §16–§22, §49–§60, §106–§108, §129–§136, §155)
- [x] Investigación previa recuperada: requirements-analysis §16.8 (Electrum/Electron Cash/Chaquopy 17.2,
      Electron Cash eb4313601), 03-target-architecture §18.9, reference-inventory fila Electrum/Electron Cash,
      ADR-0032, visión §5/§6/§10, ADR-0039, risk-list R-32..R-40.
- [ ] Electron Cash diferencial

## Electron Cash (verificado 2026-11-29)
- /tmp/Electron-Cash, remoto https://github.com/Electron-Cash/Electron-Cash, master,
  commit eb43136013ee6eec5613563c682b40795ede608e (2026-11-18), historial completo (12 840 commits, no shallow),
  árbol limpio. Licencia MIT (LICENCE); ios/ tiene LICENCE y LICENSE propios. No hace falta /tmp/ref141 (historial completo).
- Android vigente: android/build.gradle:13 chaquopy gradle 17.0.0, AGP 8.9.1, Kotlin 2.1.0;
  app/build.gradle:33-38 compileSdk/targetSdk 36, minSdk 24; :66-68 abiFilters arm64-v8a, x86_64;
  :73-88 sourceSets python srcDir "../.." include electroncash/, electroncash_plugins/fusion/, electroncash_gui/android/;
  :148-167 chaquopy version "3.13", pip --find-links ../wheels, requirements generados; pyc src/pip.
  Commit a709ca2d2 (2026-11-02) «Update android build for Python 3.13 with Chaquopy 17»: añade wheels locales
  coincurve-13.0.0 cp313 android_24 arm64/x86_64 en android/wheels (binarios en git) + hashes en build.gradle:256-279.
  Dockerfile: debian bookworm, JDK17, compila CPython 3.13.9 como build python, SDK platforms;android-36, build-tools 35.
  CI .github/workflows/build.yml build_android usa dummykeystore → APK (no AAB).
  README android dice «Python 3.8 en PATH» → desactualizado frente al Dockerfile (3.13.9). Contradicción documental.
  Prior research (req-analysis §16.8) citaba doc Chaquopy 17.2: el plugin fijado es 17.0.0 → precisar.
- Puente: App.kt:17-22 Python.start(AndroidPlatform(app)); guiMod("...") ; Daemon.kt:27-63 DaemonModel crea
  AndroidCommands (console.py:81-104, subclase de electroncash.commands.Commands) y registra gui_callback → LiveData;
  watchdog de hilos daemon/network cada 1 s. daemon.py:10-33 sys.setswitchinterval(0.001) por GIL; parchea threading.
  saveWallet en ThreadPoolExecutor de un hilo (Daemon.kt:123-146). AutoSaver (console.py:295-313) guarda cada 300 s
  "si el proceso es matado". CaptionService foreground dataSync (Manifest:47-50; Caption.kt:85-111) «hace al SO menos
  propenso a matar el proceso». Tor: no se integra en Android; README pide app Tor externa.
- Núcleo con condicionales de plataforma: util.py:388,484 (ANDROID_DATA), secp256k1.py:36-56 (darwin dll/dylib,
  Android vía coincurve, iOS enlazado en el ejecutable sys.executable, Linux .so), fusion/compatibility.py:44.
- Plugins: plugins.py:93-94 available_for por gui_name; fusion available_for qt/cmdline/android; externos zip.
- GUI por nombre: daemon.py:351-367 __import__('electroncash_gui.'+gui_name).
- iOS histórico: ios/README.rst Briefcase 0.2.6, rubicon-objc 0.2.10, Python 3.6, Xcode>=10.1, MacPorts;
  make_ios_project.sh copia ../electroncash (copia, no referencia), `python3 setup.py ios`, parchea Info.plist con plutil,
  clona fork cculianu/rubicon-objc @fe054117…, fija IPHONEOS_DEPLOYMENT_TARGET 10.0, borra .so de app_packages
  («don't work anyway on iOS»), libxml2.tbd manual, desactivar stripping/bitcode. Último cambio funcional 2021-11-23
  (iOS 15 fixups), último commit dfae55df7 2023-10-10 (cadenas). No en CI. 16 128 líneas Python ios_native + ObjC CustomCode.
  Android Dockerfile copia ios/.../ios_native para cadenas → acoplamiento.
- Escritorio: contrib/base.sh:197 PYTHON_VERSION=3.11.8 (Win, macOS, AppImage); Windows: Wine+mingw x86_64 (i686 comentado),
  PyInstaller compilado, NSIS 3.06.1 (.exe setup), reproducible; macOS make_osx codesign hardened runtime, dmgbuild;
  Linux AppImage x86_64 + sdist; snap grade devel. Firma: sign_packages GPG (python2). update_checker: releases.json firmado,
  solo notifica. Tests: electroncash/tests 23 ficheros, tox py37–py314, run-tox.yml matriz mac/ubuntu/windows;
  Android tests de ejemplo (40 líneas).

## Documentación primaria adquirida (/tmp/ref141)
- chaquopy: https://github.com/chaquo/chaquopy, sparse depth1 (product/runtime/docs/sphinx), be3fa4825a864df3fd09c289f3a10974efa2aa1c (2026-11-27), MIT.
  changelog: 17.2.0 2026-10-26 (AGP 9.5); 17.1.0 2026-10-12 (Python 3.15, .so read-only, libpython3.so abi3, SQLite FTS5);
  17.0.0 2025-12-01 (pip --only-binary; buildPython misma mayor.menor; Python 3.10 default, 3.8/3.9 retirados;
  16 KB soportado por Chaquopy pero muchos wheels fallan → usar 3.13+). versions.rst: 17.0 → Py 3.10–3.14, AGP 7.3–9.4; minSdk 24.
  android.rst:64-80 ABIs (armeabi-v7a/x86 solo ≤3.11); :528-535 multiprocessing no (System V IPC), usar multiprocessing.dummy;
  os HOME = almacenamiento interno; ssl con certifi propio.
  → EC fija 17.0.0 con Python 3.13 (Dockerfile compila 3.13.9 para buildPython) y vendoriza wheels coincurve
    cp313 android_24: coherente con --only-binary y buildPython misma minor (inferencia).
- briefcase: https://github.com/beeware/briefcase sparse depth1 docs, bcaa5fd6c22ca02b4cb50762784fe571a7a93367 (2026-11-25), BSD-3.
  iOS/xcode.md: min_os_version default 15.0; wheels binarios iOS (cp314 ios_15_4_arm64_iphoneos), repo secundario anaconda beeware;
  «any executable content must be distributed as a framework, in the Frameworks folder»; no sdists; cleanup_paths .a;
  dispositivos físicos iOS/iPadOS 17+; «Briefcase can't produce a distributable iOS artefact» → Xcode.
  android/gradle.md: AAB por defecto, APK release/debug; android_abis default arm64-v8a,x86_64; usa Chaquopy.
- cpython-docs: https://github.com/python/cpython sparse depth1, 6e8fc180ab27d2d5eec54e2e84a019771e1dcff5 (2026-11-29), PSF.
  Doc/using/ios.rst: solo modo embebido; min iOS 13.0 por omisión; .so → frameworks .fwork en Frameworks/;
  Python.xcframework «Embed & Sign»; parche app-store-compliance; privacy manifests (.xcprivacy) desde abril 2025.
  Doc/using/android.rst: embebido; herramientas Briefcase, Buildozer, Chaquopy, Flet, pyqtdeploy, Termux; releases Android en python.org.
  Doc/library/intro.rst:109-140 subprocesos Android posibles pero no soportados oficialmente; iOS ningún subproceso/multiproceso/IPC.

## Electrum (contraste) /tmp/electrum fa102a2501a9db6442330348d75c88586a94fb21 (2026-11-26), MIT
- contrib/android/buildozer_qml.spec: python-for-android (fork spesmilo, commit fijado en Dockerfile:207-213), bootstrap qt6,
  requirements hostpython3, python3, openssl, libffi, libsecp256k1, pyqt6…; android.api 36, minapi 26, ndk 28c;
  p4a_recipes con versiones y hashes. UI Python (QML) en Android, frente a UI Kotlin nativa de Electron Cash. Sin iOS.

## VoiceBlueprintPro (solo plataformas) /tmp/VoiceBlueprintPro e9a2a637d8710dfa7106c988c50be9525ce6d768, AGPL-3.0
- Escritorio: backend/ Python (FastAPI) + electron/ ; native/desktop-bridge Rust (Cargo, deps por target_os windows/macos/linux).
- Móvil: mobile/android Kotlin/Compose (app/build.gradle.kts:30-36 NDK 27.1.12297006, minSdk 29, targetSdk 36, abiFilters arm64-v8a,x86_64),
  mobile/ios Swift/SwiftUI (VoiceBlueprintKit, Widget, Share), mobile/native/{android,ios} construye sherpa-onnx (AAR/static),
  llama.cpp y OmniVoice (JNI .so con 16 KB ELF alignment, CPU; iOS xcframeworks, llama/OmniVoice dinámicos embed&sign, Metal en iOS),
  pins.json + source-checksums.json fail-closed, 17 avisos de licencia nativos (incl. GPL eSpeak NG) en assets.
- mobile/contract/SPEC.md: «Both native apps … implement exactly this spec»; openapi.json generado del backend; tokens/i18n generados;
  apps ejecutan modelos en el teléfono y pueden «drive the user's own VoiceBlueprint computer» por LAN/Tailscale/URL; sin relay ni cuentas.
- Android PhoneWorkflowWorker.kt: WorkManager CoroutineWorker + ForegroundInfo tipo MEDIA_PROCESSING (SDK≥35) o DATA_SYNC;
  pausa por THERMAL_STATUS_CRITICAL o batería <5 % sin cargar.
- iOS PhoneJobs.swift: BGContinuedProcessingTask (iOS 26) con BGTaskScheduler.supportedResources .gpu, beginBackgroundTask,
  thermalState .critical → pauseAll; Info.plist UIBackgroundModes processing, BGTaskSchedulerPermittedIdentifiers.

## VLC
- vlc-android 17fbcc953672310797009931f5945fe4dfaf8c2c (GPL-2.0), libvlc como Maven org.videolan.android:libvlc-all (investigación previa).
- libvlcsharp dca4f533f705cc6de60874f3976b6a7939ac8d55 (LGPL-2.1): un binding C# multi-TFM (LibVLCSharp.csproj:30-32) + proyectos
  por framework UI (WPF, WinUI, MAUI, Avalonia, Android AWindow…); README:110-115 LibVLC nativo en paquetes separados por plataforma.
- /tmp/ref141/vlc (otro agente) a75e766d82c461f3f5e8be7e91a8a2aaabc200c1, shallow, GPLv2/LGPL; extras/package/{win32,apple,macosx,snap…}.
- /tmp/ref141/vlc-ios (otro agente) f5be42843fee6a8c8e31b78be40c3261b3d75c9f, GPLv2+/MPLv2; VLCKit por SPM exactVersion 4.0.0-a26
  (VLC.xcodeproj/project.pbxproj:9527-9531), VLCMediaLibraryKit 0.15.0-b4. → organización multirepo con núcleo C común.

## Referencias IA móvil (clonadas por otros agentes; solo estructura)
- pocketpal-ai 25b1c1c495c8a280e5579b4ddd670c2587ddbea2 shallow, MIT: React Native 0.87.1, llama.rn 0.13.0-rc.11, whisper.rn 0.7.4;
  abiFilters arm64-v8a,x86_64; iOS entitlements increased-memory-limit y extended-virtual-addressing (PocketPal.entitlements:32,41).
- google-ai-edge-gallery e4624ebf590d9b20da531f4f60b0a03f03609321 shallow, Apache-2.0: Kotlin Android; litertlm-android 0.18.1 (Maven),
  MediaPipe tasks; minSdk 31; jniLibs pickFirsts liblitertlm_jni.so.
- MNN 73d5297bc3cfa9ad274488aec25e6cb1acc7d474 shallow, Apache-2.0: motor C++ + project/{android,ios,harmony,cross-compile}
  + apps/{Android,iOS}; MnnLlmChat CMake externalNativeBuild, minSdk 26, abiFilters arm64-v8a.
- open-edge-ai-core-app 345a9218f306a1aa9fdcb446fd4c98e258182a98 shallow, MIT: React Native 0.85.3; litertlm-android 0.11.0,
  mediapipe tasks-genai 0.10.35; noCompress litertlm/task/tflite.

## Documentación oficial consultada (WebFetch 2026-11-29)
- developer.android.com/16kb-page-size: apps con .so afectadas; target ≥35 debe soportar 16 KB en Play; desde 2027-02-01 no se publican
  actualizaciones sin 16 KB; AGP ≥8.5.1 + NDK ≥r28 alinean por defecto; r27 o menor flags -Wl,-z,max-page-size=16384.
- .../fgs/timeout: dataSync y mediaProcessing 6 h/24 h (target ≥ Android 15), onTimeout → stopSelf o RemoteServiceException.
  EC CaptionService dataSync sin onTimeout (búsqueda de ausencia); VBP sin onTimeout propio (usa WorkManager).
- .../long-running: WorkManager gestiona un foreground service (SystemForegroundService); tipo obligatorio desde API 34;
  Android 16: workers largos pueden agotar cuota de JobScheduler → FGS directo o user-initiated data transfer job.
- process-lifecycle: el sistema mata procesos por memoria; FGS → proceso «visible».
- guide/app-bundle: AAB obligatorio para apps nuevas desde agosto 2021; 4 GB comprimido; PAD/PFD.
- Apple BGContinuedProcessingTask iOS/iPadOS 26+: empieza en primer plano, Live Activity, el sistema puede terminar, prioriza
  terminar tareas sin progreso; entitlement background GPU iOS 26+. BGProcessingTask iOS 13+: solo con dispositivo inactivo.
- increased-memory-limit iOS 15+: solo algunos modelos; os_proc_available_memory.
- App Review Guidelines: 2.5.2 (no descargar/ejecutar código que cambie funcionalidad), 4.7, 2.4.2 (energía/calor), 5.2.3 (descarga
  de medios de terceros); ninguna guía menciona modelos de ML → UNVERIFIED si pesos descargados cuentan como código.
- Apple notarization: Developer ID + hardened runtime + timestamp; apps, dmg, pkg; notarytool/stapler; altool no desde 2023-11-01.
  EC make_osx firma con hardened runtime pero no hay notarytool/stapler en contrib/ (búsqueda de ausencia).
- Microsoft packaging: MSIX empaquetado / con ubicación externa / sin empaquetar (MSI/EXE); identidad de paquete para tareas en
  segundo plano, Windows AI APIs…; firma: Store re-firma MSIX; distribución directa requiere certificado CA (Azure Artifact Signing);
  SmartScreen por reputación; sin firma: bloqueo fuerte.
- Flatpak basic concepts: runtimes, bibliotecas incluidas, sandbox, portales (sin dato de arquitecturas).

## Producto
- Commit 39e982e (ws/multiplatform): doc/knowledge-base/research/multiplatform-organization-analysis.rst (nuevo),
  doc/knowledge-base/index.rst (tabla research/ + toctree), doc/engineering/document-disposition.csv (+fila PRESERVE/NONE)
  y vista .rst regenerada (282/282, 0 problemas). sphinx -W 0; check_links 0 rotos.
- Hallazgos MP-01..MP-17 (§13 del documento). Correcciones: Chaquopy 17.0.0 (no 17.2) en EC; README Android EC (Py 3.8) vs Dockerfile (3.13.9).
- Propuestas (§14, no aplicadas): req-analysis §16.8; diseño §18.9 (Python oficial Android, Python.xcframework, límites FGS 6 h,
  BGContinuedProcessingTask); visión §6 (matiz iOS 26, decisión del Responsable); R-33 (6 h + cuota WorkManager A16);
  R-35 (App Review sin mención de modelos); R-36 (AGP 8.5.1/NDK r28); SUP-C12 (formato de paquete y firma por canal);
  inventario de referencias (Chaquopy, Briefcase, CPython docs con commits).
- Pendiente: experimento Python embebido (Chaquopy 17.2 / Python oficial Android / Python.xcframework iOS) — requiere autorización
  y Xcode; WorkManager onTimeout; App Review y pesos; Smart App Control vs firma; matriz Runtime–Plataforma completa con agente de inferencia.
- Conflictos de integración previsibles: index.rst y document-disposition.csv/.rst los tocan también otros agentes.
- Siete gates verdes sobre 39e982e (árbol limpio): format, lint, types, architecture, requirements, docs, tests (1142 passed, 16 deselected).
