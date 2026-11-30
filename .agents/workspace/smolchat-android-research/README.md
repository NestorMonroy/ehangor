# SmolChat-Android: lector GGUF, variantes de CPU y ciclo de vida nativo

Actividad `smolchat-android-research` del Persistent Agent Workspace. Contenido operativo recuperado
de directorios temporales; **no es una autoridad**. La evidencia canónica y el
conocimiento consolidado están en las autoridades de destino.

## Objetivo

Conservar el arnés propio y los registros de los experimentos aislados (lector GGUF con GGUF sintéticos, getContextSizeUsed sin modelo, plantilla con emoji) del análisis de SmolChat-Android.

## Autoridades de destino

- `doc/knowledge-base/research/smolchat-android-analysis.rst`
- `doc/knowledge-base/research/model-residency-and-memory-analysis.rst`

## Evidencia publicada

- (ninguno)

## Artefactos conservados

| Ruta | Papel | SHA-256 | Identidad |
|---|---|---|---|
| `scripts/make_gguf.py` | script | `09b6d1a5bba5…` | sin hash registrado |
| `scripts/harness/io/shubham0204/smollm/GGUFReader.java` | script | `4520592809bf…` | sin hash registrado |
| `scripts/harness/io/shubham0204/smollm/SmolLM.java` | script | `247877d67401…` | sin hash registrado |
| `scripts/harness/stubs/include/android/log.h` | script | `6b616029eb30…` | sin hash registrado |
| `results/run-gguf.log` | result | `a91ccb5f2e56…` | sin hash registrado |
| `results/run-smollm.log` | result | `49e8dcead405…` | sin hash registrado |
| `results/run-emoji.log` | result | `00aae37707fd…` | sin hash registrado |
| `findings/smolchat-native-agent.md` | finding | `6aaf80b34a64…` | sin hash registrado |
| `results/host-build/build-host-x86_64/CMakeCache.txt` | build-configuration | `2f29b89853ad…` | sin hash registrado |
| `results/host-build/build-host-x86_64/build.ninja` | build-configuration | `5bc923872350…` | sin hash registrado |
| `results/host-build/build-host-x86_64/compile_commands.json` | build-configuration | `bd439ca2cce2…` | sin hash registrado |
| `results/host-build/build-arm64-sim/CMakeCache.txt` | build-configuration | `34b5f6f13811…` | sin hash registrado |
| `results/host-build/build-arm64-sim/compile_commands.json` | build-configuration | `6c75d2950c49…` | sin hash registrado (evidencia de §9) |
| `results/host-build/build-arm64-sim/build.ninja` | build-configuration | `b5cbe0b0b12e…` | sin hash registrado (evidencia de §9) |
| `results/host-build/configure.log` | build-configuration | `a30ee281054b…` | sin hash registrado |
| `results/host-build/configure-host.log` | build-configuration | `77647c31b4c5…` | sin hash registrado |
| `results/host-build/build-host.log` | build-configuration | `055ac10c95db…` | sin hash registrado |

Los nombres de los guiones se conservan tal como se usaron (identidad por nombre y
SHA-256), aunque no sigan *kebab-case*.

## Cómo reproducir

- Generar los GGUF sintéticos con `make_gguf.py`, compilar libggufreader y libsmollm del sujeto para el anfitrión con el stub `scripts/harness/stubs/include/android/log.h`, compilar las clases Java del arnés y ejecutar `java -cp … io.shubham0204.smollm.GGUFReader <lib> <gguf>`; comparar con results/run-*.log.
- Orden de compilación del anfitrión, **reconstruida** (no registrada como
  orden) desde `results/host-build/` (añadido por `preservation-corrections`,
  AP-01): `build-host-x86_64/CMakeCache.txt` marca como «variable specified on
  the command line» solo `ANDROID_ABI=x86_64` y `LLAMA_CURL=OFF`; registra
  `CMAKE_GENERATOR=Ninja`, `CMAKE_BUILD_TYPE=Release`, fuente
  `/tmp/exp142/smolchat/tree/smollm/src/main/cpp` y
  `CMAKE_CXX_FLAGS=-I<jdk>/include -I<jdk>/include/linux -I/tmp/exp142/smolchat/stubs/include`.
  Forma reconstruida: `CXXFLAGS=… CFLAGS=… cmake -S tree/smollm/src/main/cpp
  -B build-host-x86_64 -G Ninja -DANDROID_ABI=x86_64 -DLLAMA_CURL=OFF` y
  `ninja -C build-host-x86_64` (`build-host.log:1`, enlace en `:41`, `:166`,
  `:170`). Que las banderas vinieran del entorno y no de `-D` es inferencia.
  Las órdenes por objeto de `libggufreader.so` y `libsmollm.so` están en
  `build.ninja` (p. ej. `:102`–`:108`, `:120`); `compile_commands.json` solo
  cubre llama.cpp y cpu_features. `build-arm64-sim/CMakeCache.txt` añade
  `CMAKE_SYSTEM_NAME=Linux`, `CMAKE_SYSTEM_PROCESSOR=aarch64`,
  `CMAKE_EXPORT_COMPILE_COMMANDS=ON` y `ANDROID_ABI=arm64-v8a`.
  Todas las rutas son absolutas de la VM de la 1.4.2.

## Limitaciones

- La orden de compilación del anfitrión no se conservó como guion; se reconstruye desde `results/host-build/` (ver «Cómo reproducir»). Esos archivos contienen rutas absolutas de la VM de la 1.4.2 y se conservan sin modificar.
- Los registros hs_err de la JVM no se conservan (incluyen el entorno del proceso); el fallo SIGSEGV está en results/run-smollm.log.

## No conservado (con disposición)

- `/tmp/exp142/smolchat/data` — DISCARDED: GGUF sintéticos regenerables
- `/tmp/exp142/smolchat/build-host-x86_64` — DISCARDED (salvo `CMakeCache.txt`, `build.ninja` y `compile_commands.json`, conservados en `results/host-build/build-host-x86_64/`): binarios y objetos de código de terceros, reconstruibles
- `/tmp/exp142/smolchat/build-arm64-sim` — DISCARDED (salvo `CMakeCache.txt`, `compile_commands.json` y `build.ninja`, conservados en `results/host-build/build-arm64-sim/` porque la autoridad §9 los cita como evidencia de la conclusión sobre -march): objetos y CMakeFiles reconstruibles
- `/tmp/exp142/smolchat/hs_err_13642.log` — DISCARDED: Volcado de la JVM con el entorno del proceso; el fallo está resumido en el registro conservado
- `/tmp/exp142/smolchat/hs_err_null_14038.log` — DISCARDED: Volcado de la JVM con el entorno del proceso
- `/tmp/exp142/smolchat/stubs/lib` — DISCARDED: Bibliotecas vacías (sin símbolos dinámicos definidos) para enlazar sin Android; reconstruibles
- `/tmp/exp142/smolchat/java/classes` — DISCARDED: Clases compiladas del arnés conservado
- `/tmp/exp142/smolchat/tree` — DISCARDED: Copia de código de terceros y enlaces simbólicos a clones
- `/tmp/ctx142/smolchat-csv-row.txt` — INTEGRATED: Fila idéntica en la autoridad

Procedencia completa, referencias, dependencias y condiciones: `manifest.json`.
