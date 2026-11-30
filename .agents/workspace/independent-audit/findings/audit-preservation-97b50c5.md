# Auditoría independiente de preservación — ehangor 1.4.3 (§198, §14–§21)

## Alcance

Preservación del conocimiento de ejecuciones anteriores que quedó en `/tmp`:
cobertura del inventario, destinos, evidencia citada en `doc/`, disposiciones,
integridad de los artefactos recuperados, reproducibilidad, información aún no
recuperada y ausencia de credenciales o datos privados en `.agents/workspace/`.
No se auditan `ws/obligations-reconciliation` ni `ws/continuity-and-metrics`
(fuera de la configuración auditada), ni los cambios integrados después de
`97b50c5`.

## Configuración auditada

`97b50c5` (rama `process/agent-development-reconciliation`), en el worktree
`/tmp/w143-audit-preservation` (rama `ws/audit-preservation`). Comandos de
lectura de `/tmp` ejecutados el 2026-11-30.

## Método

Todo lo que sigue se comprobó con órdenes propias; las cifras del
coordinador, de los README y de los hallazgos de la recuperación no se usaron
como prueba. Las salidas temporales están en `/tmp/w143-audit-preservation-tmp/`.

1. **Muestra aleatoria propia (46 archivos, 44 existentes).** Población:
   todos los archivos de menos de 5 MB de los directorios de `/tmp` que no son
   clones de referencia, cachés, entornos virtuales, copias de ehangor ni
   `w143-*` (excluidos por nombre de directorio y por las subrutas `.git`,
   `site-packages`, `node_modules`, `_build`, `__pycache__`). Cuatro estratos
   con semilla fija (`shuf --random-source` sobre `openssl enc` con las
   frases `AP143A`…`AP143D`): 15 de `exp142`, `ev130`, `ctx1*` y
   `thyrox-eval-scratch` (18 070 archivos); 15 del resto (población B);
   10 de la población B restringida a archivos propios (`.py`, `.json`, `.md`,
   `.tsv`, `.log`…, sin construcciones HTML); 6 de directorios que no aparecen
   en el inventario. Para cada archivo: SHA-256 frente a todos los
   `manifest.json` y a todos los archivos de `.agents/workspace/`;
   `git hash-object` + `git cat-file -e` y además pertenencia al conjunto de
   objetos alcanzables desde `97b50c5` (`git rev-list --objects 97b50c5`);
   presencia del blob en `doc/` de `97b50c5`; fila del inventario o de la
   segunda pasada (ruta exacta, prefijo o SHA-256).
2. **Barrido adicional** de los directorios `tmp*` descartados por nombre:
   503 archivos `.md`/`.rst`/`.py` de nueve directorios, `git hash-object`
   de cada uno.
3. **Integridad:** `verify_preserved.py` y un recálculo propio
   (`/tmp/w143-audit-preservation-tmp/ownverify.py`) que recorre los 42
   `manifest.json` (no solo los de primer nivel), todas las claves `sha256`
   (incluidas `outputs`) y las 27 entradas `sha256_at_integration` contra el
   blob del commit `integrated_in`.
4. **Destinos:** existencia del destino de cada fila `PRESERVED_AS_EVIDENCE`
   y `PENDING_INTEGRATION` de los dos TSV y de cada `target_authorities`.
5. **Evidencia en `doc/`:** `git grep -n '/tmp/' 97b50c5 -- doc` (414
   líneas) y, para las rutas a artefactos propios (`/tmp/exp142`,
   `/tmp/ev130`, `/tmp/md140`), búsqueda de `.agents/workspace` en ±3 líneas.
6. **Disposiciones:** vocabulario de los TSV y de los manifiestos, `DEFERRED`,
   `NOT_RECOVERED` (búsqueda en `/tmp` de lo declarado no recuperado).
7. **Reproducibilidad:** regeneración de dos resultados publicados con los
   guiones conservados, sin descargar modelos.
8. **Privacidad:** búsqueda de patrones de credenciales, cookies, tokens,
   claves privadas, rutas de usuario de Windows y Linux, nombres de equipo,
   direcciones IP privadas y correos, con revisión de cada coincidencia, y
   `strings` sobre las 10 bases `queue.sqlite3` conservadas.

## Resultado de la muestra

| Estado comprobado | Archivos |
|---|---|
| Blob alcanzable desde `97b50c5` | 19 (5 de ellos también en `doc/`) |
| Blob en el almacén de objetos, no alcanzable desde `97b50c5` (árboles de trabajo de la 1.4.3) | 3 |
| SHA-256 en un manifiesto o copia en `.agents/workspace/` | 4 (además de blob) |
| Solo fila de inventario con disposición (`DISCARDED`: clones de terceros, construcciones) | 13 |
| Sin fila asignable por ruta (solo por grupo, ver AP-05) | 8 |
| Desaparecido entre la selección y la lectura (`/tmp/metrics-t76c6upq`, árbol de otro agente de la 1.4.3) | 2 |

De los 8 sin fila asignable: 5 de `thyrox-eval-scratch/pcr/` (SHA-256 igual
al de `/tmp/thyrox-pcr`, comprobado en 2 de ellos), 2 de construcciones HTML
(`ctx141/html-c`, `ctx140/ffmpeg-html`), 1 de `exp142/.../m2v-harness/target/`
y 1 (`/tmp/recovery-tools/repro/mux/e3.mkv`) de un directorio no inventariado.
Ningún archivo propio de la muestra quedó sin conservar ni sin disposición
plausible; la asignación de esos 8 a su disposición es **inferencia** por
nombre de grupo.

Barrido de `tmp*`: 496/503 blobs en Git; los 7 restantes son variantes de
`business-rules` y `uc-01-enqueue` en árboles de prueba (diff de
`tmpjj3b6qg9/rst/doc/requirements/business-rules.rst` frente a la historia:
cabecera recortada; que sean accesorios de prueba es **inferencia**).

## Hallazgos

### AP-01 (Media) — Un `NOT_RECOVERED` es recuperable y sus fuentes están descartadas

`inventory.tsv:509` declara `NOT_RECOVERED` las «órdenes de compilación del
anfitrión de libggufreader y libsmollm» («la orden exacta no se conservó»).
En `/tmp/exp142/smolchat/build-host-x86_64/` siguen existiendo
`CMakeCache.txt`, `build.ninja`, `compile_commands.json` (134 órdenes) y las
bibliotecas resultantes; `CMakeCache.txt` marca como «variable specified on
the command line» `ANDROID_ABI=x86_64` y `LLAMA_CURL=OFF`, con
`CMAKE_GENERATOR=Ninja`, `CMAKE_BUILD_TYPE=Release` y el directorio fuente;
`build-host.log:41,166,170` registra el enlace de `libggufreader.so`,
`libsmollm_cpu_features.so` y `libsmollm.so`. Lo mismo para
`build-arm64-sim` (añade `CMAKE_SYSTEM_NAME`, `CMAKE_SYSTEM_PROCESSOR`,
`CMAKE_EXPORT_COMPILE_COMMANDS`). Esas fuentes están clasificadas
`DISCARDED` (`inventory.tsv:11`, `:12`, `:15`), de modo que la orden se
perderá al limpiar `/tmp`.
Corrección propuesta: conservar en `smolchat-android-research/` las líneas de
línea de órdenes de ambos `CMakeCache.txt` (o la orden reconstruida) y
`compile_commands.json` de `build-host-x86_64`, y cambiar la fila 509.

### AP-02 (Media) — La primera pasada no es reproducible desde el repositorio y descartó por nombre

`recovery-inventory/scripts/` solo contiene los guiones de la segunda pasada
y `verify_preserved.py`/`compare_fts.py`. Los guiones que produjeron las
filas de la primera pasada y los manifiestos no están en Git ni en ningún
manifiesto (`git cat-file -e` falla y su SHA-256 no figura):
`/tmp/recovery-tools/{classify_tmp,build,meta,registered,ids_integrated,contained}.py`
y `/tmp/kr2-work/{build_inventory,materialize,update_activities}.py`. Además
`classify_tmp.py:4-6,18-24` clasifica `DISCARDED` por **nombre de
directorio** (`tmp.*`, `^build`, `^b1\d\d$`, `html`, `png$`, …) sin examinar
el contenido; 221 directorios llevan esas justificaciones genéricas. Las
comprobaciones propias (muestra y barrido de `tmp*`) no encontraron contenido
propio perdido, pero el método no lo garantiza y no puede auditarse una vez
borrado `/tmp`. `/tmp/recovery-tools` y `/tmp/kr2-work` tampoco figuran en el
inventario.
Corrección propuesta: conservar esos guiones en `recovery-inventory/scripts/`
con su SHA-256 y documentar en el README que la primera pasada descartó por
nombre.

### AP-03 (Media) — Hashes de `outputs` caducados que el verificador no ve

En `recovery-inventory/manifest.json`, `outputs[0]` (`inventory.tsv`) registra
`9366fef22be2…` y `outputs[11]`
(`findings/knowledge-recovery-second-pass.md`) `3e0c7f93dcd6…`; los archivos
de `97b50c5` tienen `aa6e729bd15d…` y `d2c263321495…`. Ambos cambiaron en
`c250cf2` sin actualizar esas entradas. `verify_preserved.py:73,79` solo
recorre `*/manifest.json` de primer nivel (39 de 42; no ve los tres de
`reference-apk-static-analysis/results/*/`) y solo la clave `artifacts`, por
eso informa `problems=0`. El recálculo propio sobre 633 entradas con
`sha256` en los 42 manifiestos da 0 ausentes y exactamente estas 2
discrepancias.
Corrección propuesta: actualizar las dos entradas y extender el verificador
a manifiestos anidados y a `outputs`.

### AP-04 (Media) — `second-pass-classification.tsv` contradice al inventario

`second-pass-classification.tsv:1569,1573,1574,1576,1577,1578,1580,1584`
mantienen `PENDING_INTEGRATION` con destino
`recovery-inventory/transfer/thyrox-evaluation/…`, que no existe en
`97b50c5`. `c250cf2` movió esos 8 archivos a `thyrox-evaluation/` y cambió
`inventory.tsv:863-870` a `PRESERVED_AS_EVIDENCE`, pero no tocó el TSV de la
segunda pasada (último cambio: `c093e1a`). Es el único conjunto de destinos
inexistentes en los dos TSV.
Corrección propuesta: actualizar las 8 filas o declarar en el README que el
TSV es una instantánea anterior a `c250cf2`.

### AP-05 (Media) — Las filas de grupo no permiten auditar archivo por archivo

123 filas de `inventory.tsv` tienen origen `/tmp/X (a, b, c, …)` y cubren
miles de archivos (p. ej. `thyrox-eval-scratch: 7587 archivos`,
`inventory.tsv:1151`). Los miembros de cada grupo no se listan en ningún
archivo del repositorio, así que la disposición de un archivo concreto solo
puede deducirse mientras exista `/tmp`. En la muestra, 8 de 44 archivos solo
pudieron asignarse a un grupo por inferencia (ver «Resultado de la muestra»).
Para los grupos `INTEGRATED`/`SUPERSEDED` por «blob idéntico» la comprobación
puede repetirse; para los `DISCARDED` por «líneas en la historia» no.
Corrección propuesta: conservar, por grupo, la lista de rutas con su SHA-256
(TSV comprimido si su tamaño lo exige).

### AP-06 (Media) — Citas de `/tmp` en `doc/` sin la ubicación conservada al lado

Rutas a artefactos propios ya conservados, citadas sin
`.agents/workspace/…` en ±3 líneas (comprobado sobre `97b50c5`):
`knowledge-base/research/reference-inventory.rst:343` y `:1856`–`:2040` (25
filas: «Ficha guardada en `/tmp/exp142/qualification` (no persistente)»;
`dataset-card-hashes.txt` está conservado y las copias de fichas son de
terceros, `DISCARDED`); `inference-qualification-analysis.rst:1432` («fuera
del repositorio, en `/tmp/exp142/qualification`»); `speech-processing-analysis.rst:74`;
`engineering/mechanism-inventory.rst:1853` (`/tmp/ev130/rsttools-pilot-evidence.json`,
conservado en `documentation-root-migration/results/rsttools-pilot/`);
`quality/verification-model.rst:1343` (`/tmp/ev130/rsttools/nullify.py`,
conservado en `documentation-root-migration/scripts/nullify.py`);
`engineering/document-disposition.rst:2368` (`/tmp/exp142/retrieval`);
`smolchat-android-analysis.rst:380,452`; `compliance-matrix.rst:8615,9231,9335`;
`execution-register.rst:550`. En `smolchat-android-analysis.rst:452` la
evidencia «EJE» citada (`hs_err_null_*.log`) está `DISCARDED`; su resumen
está en `smolchat-android-research/results/run-smollm.log` (3 coincidencias
de `SIGSEGV`/`getContextSizeUsed`), que la autoridad no nombra.
Las 131 apariciones de `/tmp/ref141` y 29 de `/tmp/ref142` son clones de terceros
identificados por commit, y las de `closure-*-clean-clone.json` son rutas
históricas de procedimiento; no se cuentan como defecto.
Corrección propuesta: añadir junto a cada cita la ruta conservada (o «no
conservado: copia de terceros»).

### AP-07 (Baja) — `SUPERSEDED` aplicado a borradores no localizados

`second-pass-classification.tsv:1665-1705` (41 borradores de mensajes de
commit de `/tmp/yt-dlp-gui-clone/sandbox/commit-messages/`) son
`SUPERSEDED` → «historia del predecesor». Comprobé el asunto (primera línea)
de cada uno contra `git log --all --format=%s` del predecesor y de ehangor:
36/41 coinciden (la cifra declarada es correcta); `t22.txt`, `adr-0026.txt`,
`t23.txt`, `t23-guide.txt` y `t23-progress.txt` no. Un contenido no
localizado no está «sustituido».
Corrección propuesta: `DISCARDED` (sin valor de reproducción) para esos 5.

### AP-08 (Baja) — Integración por líneas no reproducible exactamente

`inventory.tsv` declara `ext1.rst` «250/250 líneas presentes literalmente» e
`ext3.rst` «255/257». Con comparación de líneas no vacías sin espacios
extremos obtengo, frente a la autoridad de `478bb1d`, 249/250 y 255/257, y
frente a `97b50c5`, 248/250 y 254/257 (`7c245b4` reescribió dos líneas que
citaban `/tmp`). La normalización usada no está documentada y la cifra no
registra el commit de la autoridad.
Corrección propuesta: registrar commit y normalización en la evidencia de
cada fila `INTEGRATED` por líneas.

### AP-09 (Baja) — Elementos de `/tmp` sin inventariar

`/tmp/ref141/clone-playback.log` (12 líneas: órdenes de clonado con los
conjuntos *sparse* de vlc y otros) no tiene fila ni copia; las fichas de
`reference-inventory.rst` (fila «Clones dispersos», `:260`) dicen registrar
los archivos materializados, por lo que el riesgo es bajo (**inferencia**).
`/tmp/recovery-tools` y `/tmp/kr2-work` (ver AP-02) tampoco tienen fila.
`/tmp/sh-png` y `/tmp/sh-proto-test` (creados en la 1.4.3) no tienen fila; sus
4 `.puml` son blobs de `stakeholder-reconciliation/prototypes/` y los 14 PNG
son renderizados.

### AP-10 (Baja) — Nombre de la cuenta local de Windows en evidencia conservada

Localizado: `windows-validation-campaign/runs/t42-candidate-1/evidence/step3-run-checks.log:104`,
dentro de la ruta `tmp_path` de pytest (`C:/Users/<cuenta>/AppData/Local/Temp/…`).
Es la única ruta de perfil de usuario en `.agents/workspace/` (búsqueda
`[A-Z]:[\\/]+Users[\\/]+…`). El mismo nombre ya figura en
`doc/quality/experiments/t33-windows-results-candidate-1.json` y
`t33-windows-results-f3e041a.json` (`git grep -c` en `97b50c5`: 1 cada uno),
así que conservar el registro no amplía la exposición dentro del
repositorio. No es una credencial, pero identifica la cuenta del equipo del
Responsable. Corrección propuesta: que el Responsable decida si se sustituye
por un marcador en los tres archivos (sin reescribir historia).

### AP-11 (Baja) — Archivos del espacio de trabajo sin entrada en manifiesto

13 archivos no aparecen en ningún manifiesto: `assignment.md` y `findings/*.md`
de `stakeholder-reconciliation` (7), `agent-roles-and-skills` (3) y
`cross-authority-reconciliation` (3). Son productos de la 1.4.3 versionados
en Git, no recuperados de `/tmp`, por lo que el contenido no está en riesgo;
falta solo su SHA-256 en el manifiesto.

## Comprobaciones que pasaron

- `verify_preserved.py`: `manifests=39 artifacts=621 unverifiable=27
  problems=0`. Las 27 «no verificables» tienen `sha256_at_integration`: 27/27
  coinciden con el blob de su `integrated_in` (recálculo propio).
- Recálculo propio de 633 SHA-256 en 42 manifiestos: 0 archivos ausentes, 2
  discrepancias (AP-03).
- Vocabulario: los dos TSV y todos los manifiestos usan solo los 8 estados.
  `DEFERRED`: 0 en los TSV; las 7 apariciones en
  `documentation-root-migration/manifest.json` están en bloques `previous` de
  filas ya resueltas.
- Recuentos de `inventory.tsv` (1190 filas): 590 `PRESERVED_AS_EVIDENCE`,
  422 `DISCARDED`, 88 `INTEGRATED`, 85 `SUPERSEDED`, 5 `NOT_RECOVERED`, 0
  `PENDING_INTEGRATION`; todos los destinos de filas conservadas existen.
  Todas las `target_authorities` de los 39 manifiestos existen.
- `NOT_RECOVERED`: `inventory.tsv:510` y `:511` (`/tmp/tmp2rqu2c3t`,
  `/tmp/site`) no existen; ningún `.mkv` de `/tmp` tiene SHA-256 `43f19fc4…`
  (`:415`); no encontré guion ni orden de fusión `raw-merged` en `/tmp/exp142`
  ni en `/tmp/claude-0` (`:508`). `:509` no se sostiene (AP-01).
- Reproducibilidad (Python 3.13.18, SQLite 3.53.1, sin descargas):
  `fts_segments.py` regenera `transcript-full-text-search/results/fts-result.json`
  byte a byte, y `fts.py fts_segments.py <resultado> results/fts-evidence.json`
  regenera `doc/quality/experiments/transcript-full-text-search.json` de
  `97b50c5` byte a byte. `finalize_campaign.py results/raw-merged.json
  configuration/campaign.json configuration/provenance.json` regenera
  `doc/quality/experiments/asr-cpu-comparison.json` byte a byte.
- Privacidad: sin coincidencias de tokens de GitHub, OpenAI, AWS, Slack o
  Hugging Face, `Bearer`, claves privadas ni URL con credenciales; las
  coincidencias de «cookie», «secret» y «token» son texto de requisitos,
  mensajes de yt-dlp o un volcado de AddressSanitizer
  (`smolvectordb-run-asan.log:45`, «Array cookie»). Las bases
  `queue.sqlite3` solo contienen mensajes de error de yt-dlp y rutas
  `C:\qmd-…`. Correos: solo las direcciones `noreply` de GitHub del autor y
  del committer. Sin nombres de equipo ni IP privadas (las cadenas `10.0.*`
  son versiones de Windows). Única ruta de perfil: AP-10.
- Predecesor: 36/41 asuntos de borradores localizados (AP-07 para el resto).

## Limitaciones

- Dos archivos de la muestra desaparecieron durante la auditoría (árbol de
  otro agente); la muestra efectiva es de 44.
- La pertenencia a grupos (AP-05) y la naturaleza de los 7 archivos de
  `tmp*` no versionados son inferencias.
- No verifiqué que la historia del predecesor esté publicada en su remoto
  (sin acceso de red usado).
- `/tmp/claude-0` solo se buscó por la cadena `raw-merged`; no se revisaron
  conversaciones (§21).
- No se auditaron las construcciones HTML descartadas más allá de la muestra.

## Frontera

Auditado: preservación en `97b50c5` frente al contenido de `/tmp` el
2026-11-30. No auditado: cambios integrados después de `97b50c5`,
`ws/obligations-reconciliation`, `ws/continuity-and-metrics`, la corrección
técnica del contenido conservado y los directorios `w143-*` de la propia
ejecución. Las correcciones propuestas corresponden a la coordinación (§200).
