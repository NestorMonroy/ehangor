# Hallazgos — knowledge-recovery, segunda pasada (Knowledge Management)

- Rama `ws/knowledge-recovery-second-pass` desde
  `process/agent-development-reconciliation` (`698bae0`, que ya integra la
  primera pasada), árbol `/tmp/w143-recovery2`. Instrucción 1.4.3, §14–§21 y
  §31. Fecha: 2026-11-30.
- `write_scope`: `.agents/workspace/**` salvo las carpetas de otras
  actividades en curso o integradas de otros roles. Nada de esas carpetas se
  modificó; lo que les corresponde se entrega en `transfer/` y en propuestas.
- Objeto: los 77 directorios de `/tmp` que la primera pasada dejó `DEFERRED`
  (clasificados solo por nombre) y las 7 filas diferidas de `/tmp/ev130`
  (propuesta 7 de `knowledge-recovery.md`).

## Hito 1 — Población y método (Ejecutado)

- `scripts/scan_deferred.py` recorrió los 77 directorios y `/tmp/ev130`:
  70 189 entradas (archivos y directorios de entornos o cachés registrados sin
  recorrer); 3 directorios vacíos (`aside`, `qmd-uc`, `x`).
- Para cada archivo se calcularon el SHA-256 y el identificador de blob Git, y
  se comprobó su presencia en **todos** los blobs de la historia de ehangor
  (`git rev-list --all --objects`, 2843 blobs) y del predecesor
  (`/tmp/queued-media-downloader`, publicado; 1137 blobs). Es la comprobación
  por hash que pide la asignación; equivale a `git log --all -S` para el
  contenido completo y es más estricta.
- Para lo no versionado byte a byte, `scripts/contained_lines.py` midió la
  contención de líneas (≥ 40 caracteres) en el texto de ambas historias
  (`build_corpus.py`); para los generadores y guiones de edición se midió la
  contención de sus literales (subcadenas ≥ 30–40 caracteres). Las cifras de
  cada justificación (`k/n`) salen de esa medición.
- `scripts/classify_deferred.py` asigna a cada archivo la disposición de la
  primera regla que lo cubre y falla si alguno queda sin regla (0 sin regla).
  La regla de cada directorio se escribió tras inspeccionar su contenido
  (cabeceras, procedencia, citas en las autoridades y en los hallazgos ya
  conservados). `second-pass-classification.tsv` conserva la disposición
  archivo por archivo de la población propia (1780 archivos); los grupos
  masivos (terceros, entornos, construcciones, copias idénticas a blobs) se
  agregan en `inventory.tsv` con recuento y bytes.
- Reproducción del método: `classify_deferred.py` y `contained_lines.py`
  regeneran byte a byte la clasificación usada; `scan_deferred.py` da las
  mismas filas que el escaneo original (orden distinto según los argumentos).
  SHA-256 de la clasificación completa (20 MB, no versionada):
  `4591e4dea59e75bc5005c4e713ca36cc7932a40a3df5b749b8167055d29a4a6f`; del
  escaneo: `1d94f91c3e74678cd829d1c201dbd21d31af41e632aed3666499905c7257864d`.

## Hito 2 — Decisiones y comprobaciones discriminantes (Ejecutado)

- **`ev130/internal-links-full.json` (1,1 MB):** `SUPERSEDED`. Regenerado con
  `documentation-root-migration/scripts/anchor_labels.py` sobre el árbol de
  `355e60d` (commit que añadió `internal-links.json`): `summary`, `collisions`
  y `labels` iguales; 2695/2706 enlaces iguales; los 11 restantes difieren solo
  en `resolved` de enlaces de material de terceros que salen de la raíz (el
  valor depende de la ruta absoluta del clon). La regeneración es idéntica
  byte a byte a `inv130/neg.json`; `rst-label-map.csv` sale idéntico al
  publicado. `inv130/det.json` y `final-links.json` son el mismo archivo que
  `internal-links-full.json`.
- **`ev130/fix/` (17 MB):** `SUPERSEDED`. `before/`, `old/` y `new/` son
  blobs de la historia salvo `conv.log` y `document-disposition.rst`
  (idénticos en `old/` y `new/`; vista y registro regenerables); las 16 líneas
  añadidas por `fix.diff` están en la historia.
- **`ev130/full-compare.json`, `accepted.json`:** `SUPERSEDED`: todas las
  claves comunes son iguales a `rst-conversion-comparison.json` y
  `rst-conversion-accepted-differences.json` (la evidencia publicada añadió
  descripción y commits).
- **Generadores de la evidencia de 1.4.2 (`corr-scripts/gen/`):**
  `fts.py` regenera `transcript-full-text-search.json` **byte a byte** desde
  los medios ya conservados; `mux.py` regenera
  `multilingual-muxing-experiment.json` salvo la redacción de
  `experiment.stability_note`, corregida a mano después. Conservados en sus
  actividades.
- **JAR de PlantUML 1.2026.10:** el descargado de GitHub
  (`e9bc9e6b2eb715e8c0c929f3dcb5fc1923be13f37599b09c293c66d354e88686`) y el de
  Maven Central (`71972b58fe9208a78bbed614c806042b8404ca5f24022581d986bd9a1cc9463e`,
  el fijado en `tools/documentation/diagrams/plantuml.py`) tienen el mismo
  tamaño y el mismo listado de entradas (nombre, tamaño, fecha) pero distinto
  SHA-256. Hecho comprobado; la causa no se investigó. El SHA-256 del de GitHub
  no figura en la historia.
- **Campaña en Windows del predecesor:** los dos `qmd-validation-*.7z` tienen
  el mismo SHA-256; `val2` y `val3` son la misma ejecución (`val3` sin los
  `-wal`/`-shm`). Los JSON t33 de cada ejecución son blobs de la evidencia
  publicada.
- **Escaneo de secretos** (tokens, claves, URL con credenciales) sobre los 445
  archivos nuevos: sin hallazgos. `windows-validation-campaign/runs/t42-candidate-1/evidence/step3-run-checks.log`
  contiene en una ruta el nombre de la cuenta local de Windows, que ya figura
  en dos JSON publicados (`t33-windows-results-*.json`).

## Hito 3 — Preservación (Ejecutado)

- 445 archivos (4 895 942 bytes; el mayor, 333 263 bytes; ninguno > 5 MB) en
  14 actividades: 6 nuevas con identidad semántica
  (`windows-validation-campaign`, `engineering-mechanism-verification`,
  `work-product-model-measurement`, `kaupamex-docs-inventory`,
  `reference-apk-static-analysis`, `predecessor-analysis-space`) y 7 de la
  primera pasada ampliadas (sección «Segunda pasada» en su README y entradas
  nuevas en `artifacts`). 8 archivos de `thyrox-eval-scratch` en
  `transfer/thyrox-evaluation/` (`PENDING_INTEGRATION`).
- Criterio aplicado (§17, §21): se conserva lo propio cuyo contenido no está en
  ninguna historia y que reproduce, prueba o explica un resultado (medios,
  entradas, resultados citados, hallazgos). No se conserva: copias idénticas a
  blobs (`INTEGRATED` si el blob está en el árbol actual, `SUPERSEDED` si solo
  en la historia), generadores y guiones de edición cuyo texto está en la
  historia (`INTEGRATED`), borradores con su contenido en la historia
  (`SUPERSEDED`), salidas voluminosas regenerables por herramientas versionadas
  (`SUPERSEDED`, SHA-256 en el inventario), salidas de gates (precedente de la
  primera pasada), terceros, entornos y construcciones (`DISCARDED`).
- Renombrado por `.gitignore`: los directorios `state/` de las colas pasan a
  `queue-state/` (la ruta original figura en el manifiesto de cada artefacto).
- Incidencia: el commit `b5eb3a9` reescribió con sangría de un espacio los
  siete manifiestos ampliados; `8a1a921` restaura la sangría de dos espacios
  (cambio físico separado). No se reescribió la historia.

## Hito 4 — Verificación

- `verify_preserved.py` fallaba ya en la base (`698bae0`) con `TypeError`:
  `stakeholder-reconciliation/manifest.json` lista sus artefactos como rutas
  sin SHA-256 y `agent-roles-and-skills` registra salidas con rutas relativas a
  la raíz. Corregido en `0fd1a25` (rutas `.agents/` y `doc/` desde la raíz;
  entradas sin SHA-256 informadas como no verificables). Resultado: 32
  manifiestos, 614 artefactos, 8 no verificables, **1 problema**:
  `agent-roles-and-skills` registra para `doc/project-management/agent-coordination.rst`
  un SHA-256 que ya no coincide con el archivo (editado después de su
  integración). No es de este `write_scope`: propuesta 4.
- Gates sobre `c093e1a` con árbol limpio: `format`, `lint`, `types`,
  `architecture` y `requirements` en verde; `docs` falla con «view out of
  date» (`document-disposition.rst`), efecto previsto: la vista cuenta las
  referencias desde el workspace y la regenera la coordinación. Con la vista
  regenerada solo en el árbol de trabajo (28 líneas; restaurada después con
  `git checkout`), los siete gates pasan (tests: 1142 satisfactorias, 16
  deseleccionadas). La exclusión de ruff de `.agents/workspace` ya está
  integrada en la base.

## Artefactos no recuperados (§18)

Ninguno nuevo. Los límites de reproducción quedan como limitaciones en cada
manifiesto (rutas absolutas de `/tmp` en los guiones, órdenes de consola no
registradas para los resultados de 1.1.0 y 1.2.0, APK necesarios para regenerar
la extracción bruta). Cinco borradores de mensaje de commit del predecesor sin
commit localizado se descartan sin valor de reproducción. No se generó ningún
guion aproximado ni se presenta una reconstrucción como original.

## Propuestas para la coordinación

1. **`thyrox-evaluation`** (fuera del `write_scope`): trasladar
   `recovery-inventory/transfer/thyrox-evaluation/scripts/{census.py,conform.py,verify_copy.sh}`
   a `thyrox-evaluation/scripts/` y los cinco resultados pequeños a
   `thyrox-evaluation/results/`, con su SHA-256 (en `manifest.json` de
   `recovery-inventory`), y sustituir en `thyrox-evaluation/README.md`
   «se reconstruye con los órdenes de `findings/`» por «sus guiones se
   conservan en `scripts/`». Motivo: `findings/mechanism-population.md:64` los
   cita y vivían solo en `/tmp`.
2. **Cita a `/tmp` en una autoridad:** `doc/quality/verification-model.rst:1417`,
   sustituir «registro estructurado ``/tmp/ev130/rsttools-pilot-evidence.json``
   (fuera del repositorio;» por «registro estructurado
   ``.agents/workspace/documentation-root-migration/results/rsttools-pilot/rsttools-pilot-evidence.json``
   (antes en ``/tmp/ev130``;». Análogas:
   `doc/requirements/supplementary-specification.rst:142` y
   `doc/architecture/decisions/adr-0008-process-based-worker-pool.rst:18`
   pueden añadir `.agents/workspace/predecessor-analysis-space/snapshot/scripts/measure_footprint.py`.
3. **Índice del workspace:** este árbol actualiza `.agents/workspace/README.md`
   (seis actividades nuevas y recuentos); si la coordinación lo trata como
   índice reservado, tomar esa diferencia como propuesta.
4. **Manifiestos de otros roles:** `agent-roles-and-skills/manifest.json`
   debería registrar el SHA-256 actual de `agent-coordination.rst` o distinguir
   «SHA-256 al integrar»; `stakeholder-reconciliation/manifest.json` debería
   llevar SHA-256 por artefacto (forma de los demás manifiestos).
5. **Registro de ejecuciones:** anotar en RUN-1.4.3 la segunda pasada
   (`recovery-inventory/README.md`, «Segunda pasada»), la incidencia de
   sangría (`b5eb3a9`/`8a1a921`) y la corrección del verificador.
6. **Hallazgo técnico para la autoridad de diagramas** (decisión del
   Responsable o de Architecture): registrar que el JAR de PlantUML de GitHub
   no es el de Maven Central (mismo listado, distinto SHA-256), si se
   considera relevante para la adquisición verificada.
7. **Medios de terceros por subida del Responsable:** el archivo
   `GreenTuber-example.7z` (SHA-256 `0ef7b819…`) y los `.7z` de las
   ejecuciones en Windows solo existen en `/mnt/user-data/uploads` de esta
   sesión; su identidad queda registrada, pero su conservación fuera de la VM
   la decide el Responsable.

## Frontera

- Hecho: examen archivo por archivo de los 78 directorios; 0 filas `DEFERRED`;
  445 artefactos conservados; inventario, manifiestos, README e índice
  actualizados; verificador corregido.
- Pendiente para la coordinación: integrar la rama; regenerar la vista de
  disposición; propuestas 1–7.
- Cómo continuar: leer `recovery-inventory/README.md` («Segunda pasada»),
  este archivo y `git log ws/knowledge-recovery-second-pass`; recalcular con
  los guiones de `scripts/` si `/tmp` sigue disponible.

## Aplicación por la coordinación

- Propuesta 1 aplicada: los 8 archivos de `transfer/thyrox-evaluation/`
  pasan a `thyrox-evaluation/scripts/` y `thyrox-evaluation/results/`, con
  sus SHA-256 en el manifiesto de esa actividad y disposición
  `PRESERVED_AS_EVIDENCE`; las 8 filas del inventario cambian de actividad y
  destino. `second-pass-classification.tsv` y `classify_deferred.py`
  conservan la clasificación tal como se hizo.
- Propuesta 2 aplicada: `verification-model.rst` §13.4 cita la ubicación
  conservada del registro del piloto, con la ruta de `/tmp` como origen.
- Propuesta 4 aplicada: el manifiesto de `agent-roles-and-skills` registra
  el hash de las autoridades vivas en el momento de su integración
  (`sha256_at_integration`) en lugar de fijarlo.
