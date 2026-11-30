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

## AP-07 — borradores de mensajes de commit

- **Comprobado.** `second-pass-classification.tsv:1665-1705` (41 borradores
  de `/tmp/yt-dlp-gui-clone/sandbox/commit-messages/`). Primera línea de cada
  uno frente a `git log --all --format=%s` de `/tmp/queued-media-downloader`
  (114 asuntos) y de ehangor: no coinciden `t22`, `adr-0026`, `t23-guide`,
  `t23`, `t23-progress` (cifra de la auditoría confirmada con su método).
- **La premisa no se sostiene entera.** Con `git log --all --format=%B`:
  el commit `bd5d02a` del predecesor tiene como asunto «    Correct the
  evaluation guide after the first run» (con sangría) y su cuerpo es el de
  `t23-guide.txt` salvo la sangría y una línea final en blanco (`diff`):
  37/41 localizados. `bd5d02a` (16 archivos) reúne además los cambios de los
  otros cuatro: `adr-0026-smart-app-control-precondition.md` y el riesgo R-13
  (motivo de `adr-0026`), `yt_dlp_parameters.py` con ADR-0012 «Seguimiento
  (T23)» y la fila T23 del plan (motivo de `t23`), las pruebas y la fila T22
  del plan (motivo de `t22`), `progress_event_translator.py` y su prueba
  (cambio de `t23-progress`, cuyo motivo —un archivo ya en disco mostrado al
  0,0 %— no aparece en `bd5d02a`). Ejecutado (`git show --stat`, `grep` de
  las líneas añadidas).
- **Decisión** (en lugar del `DISCARDED` propuesto): `t23-guide`, `adr-0026`,
  `t23`, `t22` siguen `SUPERSEDED` (historia del predecesor), con la
  evidencia concreta en la columna `evidence`; `t23-progress` pasa a
  `PRESERVED_AS_EVIDENCE` (copia en
  `predecessor-analysis-space/snapshot/sandbox/commit-messages/t23-progress.txt`,
  `4d5b2294…`, 301 B): es el único registro del motivo de un cambio. La
  justificación común de las 41 filas pasa de «36/41 … los otros 5 no se
  localizan» a «37/41 …». `inventory.tsv:1175` (grupo de 41) recibe la misma
  justificación, y la fila nueva 1229 (`t23-progress.txt`) prevalece sobre
  el grupo.
- **Efecto en AP-05.** La clave de grupo de 1175 cambió;
  `group_members_second_pass.py` busca entonces el grupo único con el mismo
  directorio, disposición, destino y recuento. Salida idéntica a la anterior
  (`67dda732…`).
- **Disposición:** CORRECTED (la propuesta de la auditoría se rechaza para
  `t23-guide` y se sustituye por evidencia para los otros cuatro).

## AP-08 — cifras de integración por líneas

- **Normalización recuperada.** La primera pasada usó
  `scripts/first-pass/contained.py` (ahora conservado): líneas no vacías del
  borrador **sin recortar**, buscadas como **subcadena** del texto
  concatenado de las autoridades. Con ese guion y las autoridades de
  `478bb1d` se reproducen exactamente 8 filas: 330 (438/444), 333 (311/311),
  363 (475/477), 383 (250/250), 384 (396/396), 385 (255/257), 458
  (208/208, 208/208, 86/86) y 459 (149/156). Ejecutado. La auditoría comparó
  líneas completas recortadas, de ahí 249/250. No reproducidas: 364 y 462
  (varios archivos y autoridades; no se tocan).
- **Cambio de las cifras con la autoridad.** En `356cb9b`: ext1 249/250
  (la baja es de `7c245b4`), ext3 254/257 (la baja es de `d3ba212`, cambio
  de enlace `00-vocabulary` → `design-vocabulary`; la auditoría lo atribuyó a
  `7c245b4`). Comprobado ejecutando el guion sobre `d3ba212`, `7c245b4~1` y
  `7c245b4`.
- **Error de destino encontrado.** Fila 459 (`licenses.rst`): 149/156 en
  `reference-inventory.rst`, solo 25/156 en
  `inference-qualification-analysis.rst`, su destino declarado. Destino
  corregido en `inventory.tsv`, en `reference-inventory/manifest.json`
  (`not_preserved`) y en su README.
- **Cambio.** Columna «verificación» de las 8 filas: guion, normalización,
  commit `478bb1d` y, para 383 y 385, la cifra en `356cb9b` con el commit que
  la cambió. Las cifras históricas no se reescriben.
- **Disposición:** CORRECTED.

## AP-06 — citas de `/tmp` en `doc/`

- **Método (Ejecutado).** Barrido de los `.rst` de `doc/` (sin los cinco
  archivos del coordinador) en busca de rutas `/tmp/` a directorios propios
  (`exp142`, `ev130`, `md140`, `ctx14*`, `ev1*`, `yt-dlp-gui-clone`…) sin
  `.agents/workspace` en ±3 líneas, y cruce de cada ruta con los orígenes de
  `inventory.tsv` y de los manifiestos. Las rutas de clones de referencia
  (`/tmp/ref141/<repo>`, `/tmp/ref142`, `/tmp/thyrox`…) no se tocan.
- **Delegación.** `reference-inventory.rst` figura en `common.md` §5 entre
  las autoridades de la coordinación; la asignación delega `doc/` salvo cinco
  archivos que no lo incluyen, y `cross-authority-reconciliation` hizo lo
  mismo. Lo trato como delegado (decisión registrada aquí para el
  coordinador).
- **Cambios (`750a173`):**
  - `mechanism-inventory.rst:1853`, `verification-model.rst:1347`: ubicación
    conservada en `documentation-root-migration/` (`results/rsttools-pilot/`,
    `scripts/`).
  - `inference-qualification-analysis.rst:1432` y `reference-inventory.rst:343`:
    las copias de fichas no se conservan (terceros; `inventory.tsv`
    `cards`/`pages` `DISCARDED`); las huellas SHA-256 abreviadas (16
    caracteres; comprobado: `sha256sum BeIR_scifact.md` empieza por
    `b5f57be1839fdb75`) están en
    `inference-qualification-research/results/dataset-card-hashes.txt`
    (37 entradas).
  - `reference-inventory.rst`, 24 filas «Ficha guardada…» (la auditoría
    contó 25): cada una dice si su ficha tiene huella; 21 sí; `anton-l/earnings22`
    y `kudo-research/mustc-en-es-text-only` no; para `distil-whisper/tedlium`
    la lista conserva la de `LIUM_tedlium.md`, no la del espejo.
  - `reference-inventory.rst:482`: contenido propio de `/tmp/yt-dlp-gui-clone`
    en `predecessor-analysis-space/snapshot/`.
  - `speech-processing-analysis.rst:74`: pesos y datos de terceros no
    conservados; guiones y entradas en `asr-cpu-comparison/`.
  - `smolchat-android-analysis.rst:380`: la autoridad basa la conclusión
    sobre `-march` en `compile_commands.json` y la orden de enlace de
    `build-arm64-sim`, que estaban `DISCARDED`. Comprobado (Ejecutado): 173
    órdenes, `-march` solo en los 7 objetivos `smollm_v8*`;
    `LINK_LIBRARIES` con `-landroid -llog … -lvulkan`. Se conservan
    `compile_commands.json` y `build.ninja` (`758cfd6`, sin credenciales) y
    la cita nombra su ubicación.
  - `smolchat-android-analysis.rst:452` (**decisión con evidencia**): el
    volcado `hs_err_null_14038.log` sigue `DISCARDED` (incluye el entorno del
    proceso); `results/run-smollm.log` contiene «calling
    getContextSizeUsed(0)», `SIGSEGV` y el marco `LLMInference::getContextSizeUsed()
    const+0x4`, que es todo lo que la autoridad afirma. La cita pasa a nombrar
    el registro conservado y el motivo de no conservar el volcado.
- **Coordinador.** `document-disposition.rst:2368` (vía la fila CSV),
  `compliance-matrix.rst:8624` y `:9240`: propuestas exactas PC-1 a PC-3 en
  `findings/proposals.md`. `compliance-matrix.rst:9344` y
  `execution-register.rst:550`: procedimiento del clon limpio, sin
  propuesta.
- **Disposición:** CORRECTED en `doc/` delegado; PARTIALLY_CORRECTED en
  conjunto (tres citas dependen de PC-1 a PC-3).

## AP-10 — nombre de cuenta local en evidencia conservada

- **No se cambia** `windows-validation-campaign/runs/t42-candidate-1/evidence/step3-run-checks.log`
  (evidencia con SHA-256 registrado), ni los dos JSON de `doc/quality/experiments/`.
- **Decisión pendiente del Responsable:** sustituir o no el nombre de la
  cuenta local de Windows (dentro de la ruta `tmp_path` de pytest) por un
  marcador en los tres archivos, sin reescribir historia; si se sustituye, el
  SHA-256 de los tres cambia y hay que actualizar el manifiesto de la
  campaña y declarar la sustitución. No se copia aquí el nombre.
- **Disposición:** NOT_CORRECTED (causa: decisión reservada al Responsable).

## AP-11 — archivos sin entrada en manifiesto

- **Comprobado.** En `356cb9b` los 10 `findings/*.md` de
  `stakeholder-reconciliation`, `agent-roles-and-skills` y
  `cross-authority-reconciliation` están en `artifacts` (añadidos por
  `1dbabac`, `workspace-integrity`). Los 3 `assignment.md` restantes son
  estructurales: `check_agent_workspace.py:24-25` y la coordinación de
  agentes (`agent-coordination.rst:568`) no los exigen en `artifacts`.
  `check_agent_workspace --git`: «0 undeclared files».
- **Disposición:** CORRECTED (por `workspace-integrity`, `1dbabac`).

## P4 — camino de la evidencia publicada a sus medios

- `doc/quality/index.rst` es un índice *toctree*; la tabla va en
  `doc/quality/verification-model.rst` §9 «Política de evidencia» (autoridad
  de calidad): 9 filas que llevan de cada JSON de `quality/experiments/` que
  cita `/tmp` a su carpeta de `.agents/workspace/`, y declara que las rutas
  `/tmp` de `closure-*.json` y `t33-linux-results.json` son del entorno, no
  medios. Origen de cada fila: `grep -l <json>` sobre los manifiestos y filas
  del inventario (Ejecutado). Ninguna evidencia se edita. `750a173`.
- **Disposición:** CORRECTED.

## P7 — `transcript-full-text-search`

- `integration.state` ya era `PRESERVED_AS_EVIDENCE` con `commit` `351a05d`
  (corregido por `workspace-integrity`). La limitación contradictoria seguía
  en manifiesto y README. Comprobado (Ejecutado, Python 3.13.18, SQLite
  3.53.1): `fts.py` regenera `transcript-full-text-search.json` idéntico
  (`cmp`) y `fts_segments.py` da `fts-result.json` `f09a5c8c…`. Limitación
  reescrita en ambos. `3d9970e`.
- **Disposición:** CORRECTED.

## P8 — `multilingual-muxing`

- `mux.py:8` afirma `burn_seconds=0.149` y `copy_seconds=0.043`;
  `mux.py:94-99`, los SHA-256 de entradas, salidas y paquetes del registro.
  `/tmp/kr2-work/mux-baseline-run.err` registra el `AssertionError` de la
  línea 8 sobre una ejecución nueva. Limitación añadida en manifiesto y
  README. `3d9970e`.
- **Disposición:** CORRECTED.

## P9 y P10 — skill `experiment-reproduction`

- P9: paso 8 nuevo con el campo `reproduction_class` y los cinco grados del
  §205 (`media-recovery`, `reconstruction`, `partial-reproduction`,
  `exact-reproduction`, `independent-reproduction`), texto del §205 leído en
  la instrucción. Aplicado a los dos manifiestos con valores libres:
  `transcript-full-text-search` `exact-reproduction` (repetido hoy byte a
  byte); `multilingual-muxing` `partial-reproduction` (misma VM, mismas
  versiones, 11/19 SHA-256 iguales). `kind` se conserva.
- P10: el paso 2 decía que `ruff` examina `.agents/`; ahora remite a
  `common.md` §6 y a `pyproject.toml` (`extend-exclude`). Comprobado:
  `ruff check` sobre las copias de AP-02 da 368 errores y los gates `format` y
  `lint` pasan.
- **Disposición:** CORRECTED (ambas). `3d9970e`.

## Verificaciones finales

- `uv run python -m tools.governance.check_agent_workspace --git`: «45
  folders; 752 artifacts; 0 problems; 0 undeclared files».
- `python3 -I .agents/workspace/recovery-inventory/scripts/verify_preserved.py`:
  `manifests=45 artifacts=725 unverifiable=27 problems=0`.
- `uv run python -m tools.verification.run_checks` sobre `3d9970e` (más este
  hallazgo sin commitear): `docs` FAILED solo por «view out of date» de
  `document-disposition.rst`. Con la vista regenerada en el árbol (36 líneas
  cambiadas) los siete gates PASSED; pytest 1196 total, 1180 passed, 16
  deselected (las mismas cifras que en `workspace-integrity`: sin
  regresión). Vista restaurada con `git checkout`; no se commitea.
- `uv run sphinx-build -E -W -q -b html doc /tmp/w143-prescor-tmp/html`:
  salida 0.
- `ruff check` y `ruff format --check` sobre `scripts/` de esta actividad:
  sin errores.

## Incidencias

- Dos premisas de la auditoría corregidas con evidencia: números de línea de
  AP-01 (484, 485, 488, no 11, 12, 15) y pasada de los guiones de
  `kr2-work` (segunda, no primera, AP-02); recuento de filas de grupo de AP-05
  (180 + 13, no 123); `sh-proto-test` no son blobs (AP-09); `t23-guide` sí
  está en la historia (AP-07); la baja de ext3 es de `d3ba212` (AP-08).
- Error nuevo encontrado y corregido: destino de `licenses.rst`
  (`inventory.tsv:459`, AP-08).
- Evidencia citada que estaba descartada: `build-arm64-sim/compile_commands.json`
  y `build.ninja` (AP-06).
- `common.md` §5 lista el inventario de referencias como autoridad de la
  coordinación; lo edité por la delegación de `doc/` de la asignación (ver
  AP-06). Si la coordinación no lo considera delegado, `750a173` contiene
  los cambios exactos.

## Frontera

- Hecho: AP-01 a AP-11 y P4, P7–P10 con su disposición; tabla en
  `findings/dispositions.md`; propuestas PC-1 a PC-3 en `findings/proposals.md`.
- Pendiente: integración por la coordinación (vista de disposición, PC-1 a
  PC-3, decisión AP-10 del Responsable).
- Cómo continuar: leer `findings/dispositions.md` y `git log
  ws/preservation-corrections`; repetir AP-05 con
  `scripts/untracked_rows.py`, `group_members_second_pass.py` y
  `group_members.py` mientras exista `/tmp`.
