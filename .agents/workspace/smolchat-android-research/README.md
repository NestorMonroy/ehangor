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

Los nombres de los guiones se conservan tal como los registra la evidencia
(identidad por nombre y SHA-256), aunque no sigan *kebab-case*.

## Cómo reproducir

- Generar los GGUF sintéticos con `make_gguf.py`, compilar libggufreader y libsmollm del sujeto para el anfitrión con el stub `scripts/harness/stubs/include/android/log.h`, compilar las clases Java del arnés y ejecutar `java -cp … io.shubham0204.smollm.GGUFReader <lib> <gguf>`; comparar con results/run-*.log.

## Limitaciones

- La orden exacta de compilación del anfitrión no se conservó como guion (solo los registros de configuración y construcción, no versionados); el procedimiento está descrito en la autoridad (§ «Experimentos ejecutados»).
- Los registros hs_err de la JVM no se conservan (incluyen el entorno del proceso); el fallo SIGSEGV está en results/run-smollm.log.

## No conservado (con disposición)

- `/tmp/exp142/smolchat/data` — DISCARDED: GGUF sintéticos regenerables
- `/tmp/exp142/smolchat/build-host-x86_64` — DISCARDED: Compilación de código de terceros, reconstruible
- `/tmp/exp142/smolchat/build-arm64-sim` — DISCARDED: Configuración CMake reconstruible; la conclusión sobre -march está en la autoridad
- `/tmp/exp142/smolchat/hs_err_13642.log` — DISCARDED: Volcado de la JVM con el entorno del proceso; el fallo está resumido en el registro conservado
- `/tmp/exp142/smolchat/hs_err_null_14038.log` — DISCARDED: Volcado de la JVM con el entorno del proceso
- `/tmp/exp142/smolchat/configure.log, configure-host.log, build-host.log` — DISCARDED: Registros de configuración y construcción de código de terceros
- `/tmp/exp142/smolchat/stubs/lib` — DISCARDED: Bibliotecas vacías (sin símbolos dinámicos definidos) para enlazar sin Android; reconstruibles
- `/tmp/exp142/smolchat/java/classes` — DISCARDED: Clases compiladas del arnés conservado
- `/tmp/exp142/smolchat/tree` — DISCARDED: Copia de código de terceros y enlaces simbólicos a clones
- `/tmp/ctx142/smolchat-csv-row.txt` — INTEGRATED: Fila idéntica en la autoridad

Procedencia completa, referencias, dependencias y condiciones: `manifest.json`.
