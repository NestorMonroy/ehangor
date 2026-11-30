# Correcciones de preservación — hallazgos

Actividad `preservation-corrections`, RUN-1.4.3, §198 y §200. Base
`356cb9b`. Fuentes: `independent-audit/findings/audit-preservation-97b50c5.md`
(AP-01 a AP-11) y `clean-configuration-recovery/findings/proposals.md`
(P4, P7, P8, P9, P10). Lectura de `/tmp` del 2026-11-30; salidas temporales
en `/tmp/w143-prescor-tmp/` (no se conservan salvo lo que se cita).

La tabla de disposiciones está en `findings/dispositions.md`; las propuestas
para autoridades del coordinador, en `findings/proposals.md`.

## AP-01 — órdenes de compilación del anfitrión (smolchat)

- **Premisa comprobada.** `inventory.tsv:509` era `NOT_RECOVERED` («la orden
  exacta no se conservó»). En `/tmp/exp142/smolchat/build-host-x86_64/`
  existen `CMakeCache.txt` (32 945 B), `build.ninja` (294 767 B) y
  `compile_commands.json` (147 200 B, 134 entradas). `CMakeCache.txt:17-18,742-743`
  marcan «variable specified on the command line» para `ANDROID_ABI=x86_64` y
  `LLAMA_CURL=OFF`; `:931` `CMAKE_GENERATOR=Ninja`; `:942` fuente
  `tree/smollm/src/main/cpp`. `build-host.log:1,41,166,170`: `ninja` en
  `build-host-x86_64`, enlace de `libggufreader.so`,
  `libsmollm_cpu_features.so`, `libsmollm.so`. Inspeccionado.
- **Corrección de la premisa.** La auditoría cita las filas `DISCARDED` como
  `inventory.tsv:11`, `:12`, `:15`; en `97b50c5` y en `356cb9b` esas líneas
  son `/tmp/audit140-png`, `/tmp/b121`… Las filas afectadas son **484**
  (`build-host-x86_64`), **485** (`build-arm64-sim`) y **488**
  (`configure.log, configure-host.log, build-host.log`).
- **Hecho nuevo.** `compile_commands.json` no contiene ninguna fuente de
  smollm (122 de `external/`, 12 de `llama.cpp`): las órdenes de
  `libggufreader` y `libsmollm` solo están en `build.ninja` (`:102-108`,
  `:120`, `:80`). Por eso `build.ninja` se conserva. Ejecutado (lectura JSON).
- **Privacidad.** Los 7 archivos: 0 coincidencias de
  `token|secret|passw|api[_-]?key|bearer|cookie|BEGIN .*PRIVATE|https?://…@`
  y ninguna ruta `/home`, `/Users`, `/root`. Contienen rutas absolutas de la
  VM (`/tmp/exp142/smolchat/...`, `/usr/lib/jvm/java-21-openjdk-amd64`).
  Ejecutado (`grep -Eic`).
- **Cambio.** Copias sin modificar (`cp -p`, SHA-256 origen = copia) en
  `smolchat-android-research/results/host-build/`:
  `build-host-x86_64/{CMakeCache.txt,build.ninja,compile_commands.json}`,
  `build-arm64-sim/CMakeCache.txt`, `configure.log`, `configure-host.log`,
  `build-host.log` (≈ 512 KB). Manifiesto: 7 artefactos nuevos
  (`role: build-configuration`, nota de rutas absolutas), `not_preserved`
  ajustado, limitación sustituida; README: orden **reconstruida** (origen de
  `CMAKE_C_FLAGS`/`CMAKE_CXX_FLAGS` por entorno o `-D`: inferencia, no
  decidible desde la caché). `inventory.tsv`: 509 → `PRESERVED_AS_EVIDENCE`;
  488 → `PRESERVED_AS_EVIDENCE`; 484 y 485 siguen `DISCARDED` (binarios,
  objetos) con la excepción anotada; 4 filas nuevas al final para los
  archivos CMake (no se insertan filas en medio para no desplazar las
  referencias `inventory.tsv:NNN`).
- **No conservado, con motivo.** `.ninja_log`, `.ninja_deps`, `CMakeFiles/`,
  `cmake_install.cmake`, `build.ninja` y `compile_commands.json` de
  `build-arm64-sim` (312 KB y 167 KB; la conclusión de §9 de la autoridad
  depende de la configuración, que está en su `CMakeCache.txt`), bibliotecas.
- **Verificación.** Ver «Verificaciones finales».
- **Disposición:** CORRECTED.

## AP-03 — hashes de `outputs`

- **Comprobado en `356cb9b`.** `recovery-inventory/manifest.json` ya no tiene
  clave `outputs`; `inventory.tsv` y
  `findings/knowledge-recovery-second-pass.md` tenían en el manifiesto
  `aa6e729bd15d…` y `d2c263321495…`, iguales a los archivos (corregido por
  `workspace-integrity`, nota en el propio manifiesto). `check_agent_workspace`
  rechaza la clave `outputs` (`tools/governance/check_agent_workspace.py:143`).
- **Manifiestos «anidados».** Los tres
  `reference-apk-static-analysis/results/*/manifest.json` no son manifiestos
  de actividad sino extracciones de `AndroidManifest.xml` (claves `package`,
  `permissions`, `components`); el manifiesto de la actividad los declara (3
  apariciones). La parte del hallazgo que pedía que el verificador los
  recorriera no se sostiene. Recálculo propio sobre los 47 `manifest.json`
  bajo `.agents/workspace/` (todas las parejas `path`+`sha256` a cualquier
  profundidad): 688 comprobadas, 0 discrepancias.
- **Ejecutado en `356cb9b`:** `check_agent_workspace --git` → «44 folders;
  715 artifacts; 0 problems; 0 undeclared files»; `verify_preserved.py` →
  `manifests=44 artifacts=688 unverifiable=27 problems=0`.
- **Disposición:** CORRECTED (por `workspace-integrity`, `00f213b`); la
  extensión a manifiestos anidados, REJECTED (no son manifiestos de
  actividad).

## Frontera

- Hecho: AP-01, AP-03.
- Pendiente: AP-02, AP-04 a AP-11, P4, P7–P10, verificaciones finales.
