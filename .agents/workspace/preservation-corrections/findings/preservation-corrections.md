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

## AP-02 — guiones de la primera pasada y descarte por nombre

- **Premisa comprobada, con una corrección.** Los guiones de
  `/tmp/recovery-tools/` (fechas 05:37–06:44; commits `478bb1d` 06:11 y
  `5ef1741` 06:44) son de la primera pasada. Los tres de `/tmp/kr2-work/`
  (`build_inventory.py`, `materialize.py`, `update_activities.py`, 07:23–07:28)
  son de la **segunda** pasada (`c093e1a`, 07:32), no de la primera.
  `build_inventory.py` coincide con `scripts/replace_deferred_rows.py` de
  `c093e1a` salvo espacios y el nombre en «Uso» (diff sin espacios: 1 línea);
  `materialize.py` y `update_activities.py` no tenían copia. Ninguno de los 11
  estaba en Git (`git cat-file -e` sobre `git hash-object`: ausente en la
  base). `/tmp/kr2-work/final/*.py` son idénticos (SHA-256) a los guiones de
  `c093e1a`. Ejecutado.
- **Cambio.** Copias con `cp -p` (SHA-256 iguales al origen) en
  `recovery-inventory/scripts/first-pass/` (8 `.py` y `tmpdirs.tsv`, entrada de
  `classify_tmp.py`) y `scripts/second-pass/` (3 `.py`); 12 artefactos en el
  manifiesto con `origin` y nota; README (tabla de contenido y limitación
  «Descarte por nombre»); limitación en el manifiesto. `ruff check` sobre las
  copias: 368 errores; no se reformatean (§19.4) y `.agents/workspace` está
  excluido de los gates.
- **Descarte por nombre.** `classify_tmp.py:4-7,18-26` decide por nombre y
  remoto. Recuento en `inventory.tsv`: 158 «Temporal del sistema o de
  herramientas» + 63 «Construcción o salida generada, reconstruible» = 221
  (cifra de la auditoría confirmada); además 32 «Entorno virtual» y 4
  «Material de terceros» por la misma regla.
- **Evaluación por muestra (Ejecutado).** Población: 217 de los 221
  directorios que aún existen, sin `claude-0` ni `claude-tool-results`
  (conversaciones, §21). 30 elegidos con `shuf --random-source` sobre
  `openssl enc -aes-256-ctr -pass pass:PC143AP02` (semilla propia). 3235
  archivos; 225 de tipo propio (fuera de `.doctrees`, `_static`, `.git`,
  `__pycache__`, < 2 MB). `git hash-object` + `git cat-file -e`: 217 en el
  almacén de objetos de ehangor; 8 no: `tmp55liz6k9` y `tmp05ynay9c`
  (`kept.md`, `moved.md`, `sample_baseline.txt`), `tmpwa3rheux/11.json`
  («Tarjeta nueva de thyrox»): cadenas localizadas en
  `/tmp/thyrox-pcr/tests/verify/test_check_baseline_paths.py` y
  `tests/task/test_board_ordinal_identity.py` (accesorios de pruebas de un
  tercero); `tmp.B7PSORmZVl/.../uc-01-enqueue.md` y
  `tmpv0ozuh_7/.../business-rules.md` (marcador `rules:start` duplicado;
  accesorio de prueba: **inferencia**, ya señalada por la auditoría). Resultado
  por archivo: `results/name-classification-sample.tsv`. Ningún contenido
  propio perdido en la muestra; no se extrapola como garantía.
- **Disposición:** CORRECTED.

## AP-04 — `second-pass-classification.tsv` frente al inventario

- **Premisa comprobada.** Filas 1569, 1573, 1574, 1576, 1577, 1578, 1580 y
  1584: `PENDING_INTEGRATION` → `recovery-inventory/transfer/thyrox-evaluation/…`
  (inexistente). Los 8 archivos están en `thyrox-evaluation/{results,scripts}/`
  con el mismo SHA-256 (comprobado uno a uno) e `inventory.tsv:863-870` los
  declara `PRESERVED_AS_EVIDENCE`. Las filas 1570–1583 no listadas eran
  `SUPERSEDED` y no se tocan (el encargo decía «1569–1584»; solo 8 son
  `PENDING_INTEGRATION`).
- **Decisión: alinear, conservando el estado histórico en la fila.** El TSV
  es la clasificación vigente archivo por archivo que se usa para auditar los
  destinos; dejar un destino inexistente obliga a cada lector a reconciliar
  con el inventario. La clasificación de `c093e1a` no se pierde: queda en la
  columna `evidence` de cada fila («c093e1a: PENDING_INTEGRATION → <destino
  anterior>; trasladado por c250cf2») y en la historia Git. No se añade
  columna (cambiaría las 1780 filas) ni se reescriben las cifras históricas
  del README (se añade una nota tras la tabla «Segunda pasada»).
- **Verificación (Ejecutado).** Recuento por disposición del TSV: 448
  `PRESERVED_AS_EVIDENCE`, 0 `PENDING_INTEGRATION`, 104 `INTEGRATED`, 186
  `SUPERSEDED`, 1042 `DISCARDED`. Todos los destinos `PRESERVED_AS_EVIDENCE`
  de los dos TSV existen (bucle `[ -e ]`: 0 ausentes).
- **Disposición:** CORRECTED.

## AP-05 — miembros de las filas de grupo

- **Premisa comprobada, con corrección de cifra.** `inventory.tsv` tiene 180
  filas `<dir>: <n> archivos` de la segunda pasada (la auditoría cita 123; mi
  recuento por identidad `^.+: \d+ archivos$`), 7 filas de directorio de la
  primera pasada con origen `/tmp/X (…)` (323, 364, 375, 414, 431, 461, 462) y
  6 con patrones (`*.diff`, `*.log`…: 292, 328, 331, 332, 423, 472). Ningún
  archivo del repositorio listaba sus miembros.
- **Fuente de los miembros.** `/tmp/kr2-work/classified2.tsv` (70 189 filas,
  SHA-256 por archivo, idéntico a `classified.tsv`) es la clasificación de la
  que `build_inventory.py` derivó los grupos. `scripts/group_members_second_pass.py`
  reproduce la clave de agrupación de `build_inventory.py:31-34` y asigna las
  180 filas (recuento igual en las 180; 0 sin asignar). Muestra aleatoria de
  400 miembros (semilla 143205) contra `/tmp` actual: 400/400 iguales en
  tamaño y SHA-256. Ejecutado.
- **Cambio.** `recovery-inventory/group-members.tsv.gz` (1 245 453 B,
  `gzip -9 -n`): 73 926 miembros de 205 filas de grupo (180 + 7 + 6 + 12 filas de
  grupo nuevas de AP-09); 19 archivos de los listados se remiten a su fila
  propia. Columnas `inventory_line, group, disposition, path,
  size, sha256, source`. Generado con `scripts/untracked_rows.py`,
  `scripts/group_members_second_pass.py` y `scripts/group_members.py` (pasan
  `ruff check` y `ruff format --check`; los reescribí para ruff y comprobé que
  sus salidas son idénticas byte a byte a las de los borradores ejecutados:
  `ae35f333…` para el TSV sin comprimir, `0d4641b0…` para el `.gz`).
- **Volumen y decisión.** Son decenas de miles: SHA-256 solo para los 11 029
  miembros no descartados (la disposición `INTEGRATED`/`SUPERSEDED` se apoya
  en el contenido y puede recomprobarse contra la historia); para los
  `DISCARDED` (58 743 de la segunda pasada, en su mayoría terceros,
  construcciones y entornos) solo ruta y tamaño. Sin comprimir serían 11 MB;
  con todos los SHA-256, 3,5 MB comprimidos.
- **Límites.** En las 7 filas de directorio de la primera pasada la
  pertenencia es por directorio (**inferencia**; los archivos con fila propia
  se marcan con ella: 19). La fila 463 (objetos `.git` de `ref141`/`ref142`)
  no se lista. Los listados de la primera pasada y de AP-09 reflejan `/tmp` el
  2026-11-30, no el momento de la clasificación.
- **Muestra de la auditoría.** Los 8 archivos «sin fila asignable» quedan
  cubiertos: 5 de `thyrox-eval-scratch/pcr/` y los de `ctx141/html-c`,
  `ctx140/ffmpeg-html` por el archivo de miembros (7 169 rutas de
  `thyrox-eval-scratch/pcr/`; fila 292); `m2v-harness/target/` y
  `recovery-tools/repro/mux/e3.mkv` por filas nuevas (AP-09).
- **Disposición:** CORRECTED.

## AP-09 — elementos de /tmp sin fila

- **Comprobado.** Sin fila en `inventory.tsv`: `/tmp/ref141/clone-playback.log`,
  `/tmp/recovery-tools` (588 archivos), `/tmp/kr2-work` (567), `/tmp/sh-png`
  (8), `/tmp/sh-proto-test` (21) y, además (no señalado por la auditoría salvo
  un archivo de la muestra), `/tmp/exp142/experiments/m2v-harness/target`
  (696 archivos; solo el binario tenía fila, 402).
- **Corrección de la auditoría.** «sus 4 `.puml` son blobs» vale para
  `sh-png` (blobs de `d0f032b`); los 10 `.puml` de `sh-proto-test` **no** son
  blobs: son pruebas de sintaxis de PlantUML Salt de 3–20 líneas («title
  Prueba», «Bob -> Alice : hi»). Ejecutado (`git hash-object`, lectura).
- **Hecho nuevo.** `clone-playback.log` registra tres `sparse-checkout set`
  fallidos («is not a directory») para vlc, FFmpeg y xbmc; los clones tienen
  hoy conjuntos distintos (`git sparse-checkout list`: p. ej. vlc incluye
  `/modules/video_output/` y FFmpeg `/libavutil/hwcontext.h`, que la orden
  registrada no tenía),
  así que se repitieron con otra orden no registrada (**inferencia**). Las
  fichas del inventario de referencias describen el estado final.
- **Cambio.** Copias: `reference-inventory/results/clone-playback.log`;
  `recovery-inventory/scripts/first-pass/` además de los guiones de AP-02:
  `registered.tsv`, `plan.tsv`, `not_preserved.tsv`, `ident.json`,
  `verif.json`, `reg-hashes` (entradas y salidas de `build.py`, que las lee
  de su directorio: `build.py:23,73,92,188-189`) y `ruff-tmp.toml`;
  `scripts/second-pass/peek.sh`. Sin credenciales (búsqueda de patrones; las
  coincidencias son «tokenizer»). 33 filas nuevas al final de `inventory.tsv`
  (1196–1228): 21 de artefactos conservados y 12 de grupo con disposición
  (`repro/` DISCARDED; `disc/` DISCARDED: copia del repositorio para la prueba
  discriminante, 498/501 blobs y 3 mutantes de una línea; `rows/`
  SUPERSEDED; corpus DISCARDED; datos intermedios de la segunda pasada
  SUPERSEDED; borradores SUPERSEDED; `il/` DISCARDED, 516/521 blobs y 5
  `.pyc`; `sh-png` 4 `.puml` INTEGRATED y 4 PNG DISCARDED; `sh-proto-test`
  DISCARDED; `target/` DISCARDED). `model2vec-batch-order/manifest.json`:
  entrada `not_preserved` para `target/`.
- **Sobre `classified2.tsv` (20 MB).** No se conserva: su contenido útil
  queda en `second-pass-classification.tsv` (población propia) y en
  `group-members.tsv.gz` (grupos); se pierde el SHA-256 de los miembros
  `DISCARDED` (decisión de AP-05).
- **Disposición:** CORRECTED.

## Frontera

- Hecho: AP-01 a AP-05, AP-09.
- Pendiente: AP-06, AP-07, AP-08, AP-10, AP-11, P4, P7–P10, verificaciones
  finales.
