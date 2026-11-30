# Inventario de recuperación del conocimiento

Actividad `recovery-inventory` (Knowledge Management, `knowledge-recovery`).
Inventario de los artefactos propios que vivían solo en directorios temporales
de la VM, con su disposición, y evaluación de la ausencia de pérdida de
información. **No es una autoridad**: las disposiciones de artefactos son
operativas; la coordinación integra.

## Contenido

| Ruta | Responsabilidad |
|---|---|
| `inventory.tsv` | Una fila por artefacto identificado: actividad, identidad, ruta de origen, SHA-256, registro previo, verificación, disposición, destino y justificación |
| `verification.json` | Verificación de hashes por actividad y reproducciones de la evidencia publicada |
| `scripts/verify_preserved.py` | Verificador: recalcula el SHA-256 de cada artefacto de los manifiestos y comprueba que sigue registrado en la evidencia que cita; sale con 1 si algo no coincide |
| `scripts/compare_fts.py` | Comparación de una nueva ejecución de `fts_segments.py` con la matriz publicada |
| `scripts/scan_deferred.py`, `build_corpus.py`, `contained_lines.py`, `classify_deferred.py`, `replace_deferred_rows.py` | Segunda pasada: escaneo por archivo (SHA-256 y blob Git), corpus de las historias, contención de líneas, clasificación por reglas (falla si un archivo queda sin regla) y sustitución de las filas diferidas |
| `scripts/first-pass/` | Copias ejecutadas, sin reformatear, de los guiones de la primera pasada (`/tmp/recovery-tools`): `classify_tmp.py` (disposición de directorios por nombre), `build.py`, `meta.py`, `registered.py`, `ids_integrated.py`, `contained.py` y las versiones previas de `compare_fts.py` y `verify_preserved.py`; `tmpdirs.tsv` es la entrada de `classify_tmp.py`. Añadidas por `preservation-corrections` (AP-02); no pasan `ruff` (excluido de los gates) |
| `scripts/second-pass/` | Copias ejecutadas de `materialize.py`, `update_activities.py` y `build_inventory.py` (nombre ejecutado de `replace_deferred_rows.py`) de `/tmp/kr2-work` (AP-02) |
| `group-members.tsv.gz` | Miembros archivo por archivo de las filas de grupo o de patrón de `inventory.tsv` (AP-05; ver «Filas de grupo») |
| `second-pass-classification.tsv` | Disposición archivo por archivo de la población propia de los directorios diferidos (1780 archivos) |
| `findings/knowledge-recovery.md` | Hallazgos de la primera pasada, incidencias y propuestas para la coordinación |
| `findings/knowledge-recovery-second-pass.md` | Hallazgos de la segunda pasada, comprobaciones discriminantes y propuestas |

## Disposiciones

Los identificadores son los ocho estados de la coordinación de agentes
(`.agents/context/common.md`, §8), en inglés para los datos:

| Identificador | Estado |
|---|---|
| `INTEGRATED` | Integrado en una autoridad (contenido presente en `doc/`; se indica cómo se comprobó) |
| `PRESERVED_AS_EVIDENCE` | Conservado como evidencia en `.agents/workspace/<actividad>/` |
| `PENDING_INTEGRATION` | Pendiente de integración |
| `DEFERRED` | Diferido con fundamento (no examinado artefacto por artefacto o relación pendiente) |
| `SUPERSEDED` | Sustituido (copia, extracto o versión cuyo contenido está en otro artefacto conservado o en una autoridad) |
| `DISCARDED` | Descartado con justificación (terceros, construcciones, entornos, temporales) |
| `UNVERIFIABLE` | No verificable |
| `NOT_RECOVERED` | No recuperado |

## Cifras

Filas de `inventory.tsv`: 594 tras la primera pasada; 1191 tras la segunda.

| Disposición | Primera pasada (actividad / directorio / total) | Segunda pasada (actividad / directorio / total) |
|---|---:|---:|
| `PRESERVED_AS_EVIDENCE` | 142 / 0 / 142 | 590 / 0 / 590 |
| `INTEGRATED` | 27 / 0 / 27 | 29 / 59 / 88 |
| `SUPERSEDED` | 15 / 0 / 15 | 20 / 65 / 85 |
| `DISCARDED` | 43 / 278 / 321 | 45 / 377 / 422 |
| `DEFERRED` | 7 / 77 / 84 | 0 / 0 / 0 |
| `NOT_RECOVERED` | 5 / 0 / 5 | 5 / 0 / 5 |
| `UNVERIFIABLE` | 0 / 0 / 0 | 0 / 0 / 0 |
| `PENDING_INTEGRATION` | 0 / 0 / 0 | 0 / 0 / 0 |

En la primera pasada una fila de directorio agrupaba todo su contenido; en la
segunda, cada directorio diferido se sustituye por una fila por artefacto
conservado y una fila por grupo (disposición, destino, justificación) con
recuento y bytes en «verificación». Las cifras de filas no son comparables
entre columnas; las de archivos están en «Segunda pasada».

Medios propios con SHA-256 registrado previamente: 23 (22 en los seis JSON de
experimentos y `wer_paired.py` en el análisis de cualificación). **Los 23 se
localizaron y coinciden**; ninguno difiere. Los otros 119 artefactos
conservados no tenían hash registrado: su SHA-256 queda fijado ahora en los
manifiestos; para ocho de ellos (entradas brutas y `finalize_m2v.py`) la
identidad se apoya además en que regeneran la evidencia publicada byte a byte.

Reproducción (§205, sin descargar modelos):

| Evidencia | Resultado |
|---|---|
| `asr-cpu-comparison.json` | Regenerada byte a byte por `finalize_campaign.py` desde las entradas conservadas |
| `qwen3-asr-cpu-transcription.json` | Regenerada byte a byte por `finalize_qwen3_asr.py` |
| `model2vec-batch-order.json` | Regenerada byte a byte por `finalize_m2v.py` |
| `whisper-cpp-cpu-transcription.json` | Regenerada byte a byte por `finalize_evidence.py` (guiones en sus rutas originales) |
| `transcript-full-text-search.json` | Nueva ejecución de `fts_segments.py`: resultado bruto idéntico (`f09a5c8c…`) y matriz igual a la publicada |
| `multilingual-muxing-experiment.json` | Nueva ejecución de `run.sh`: 11/19 hashes iguales; los 8 MKV difieren por metadatos del multiplexor, como declara su `stability_note`; hashes de paquetes iguales |
| `path-dependencies.json` (1.3.0) | Regenerada igual salvo `date` |
| `rst-label-map.csv` (1.3.0) | Regenerada byte a byte |

Son reproducciones parciales (finalización o experimento sintético); ninguna
repite la inferencia de modelos.

## Segunda pasada

Examen archivo por archivo de los 77 directorios diferidos y de las 7 filas
diferidas de `/tmp/ev130` (método y comprobaciones:
`findings/knowledge-recovery-second-pass.md`).

| Disposición (por archivo) | Archivos | Bytes |
|---|---:|---:|
| `PRESERVED_AS_EVIDENCE` | 440 | 4 858 387 |
| `PENDING_INTEGRATION` | 8 | 45 107 |
| `INTEGRATED` (blob en el árbol actual, generador o borrador integrado) | 6930 | 47 299 117 |
| `SUPERSEDED` (blob solo en la historia, copia, versión anterior o salida regenerable) | 4026 | 115 832 506 |
| `DISCARDED` (terceros, entornos, construcciones, salidas de gates, pruebas triviales) | 58 785 | 2 171 189 933 |

Cifras de `c093e1a`. Los 8 `PENDING_INTEGRATION` se trasladaron a
`thyrox-evaluation/` en `c250cf2`; `second-pass-classification.tsv` los
registra ahora como `PRESERVED_AS_EVIDENCE` con su destino actual y conserva
en la columna `evidence` el estado y el destino de `c093e1a` (AP-04,
`preservation-corrections`).

Copiados al workspace: 445 archivos únicos (4 895 942 bytes; ninguno supera
5 MB) en 14 actividades, seis de ellas nuevas. Decisiones sobre lo grande:
`internal-links-full.json` (1,1 MB) es `SUPERSEDED` porque se regenera con el
guion conservado (diferencias solo en rutas absolutas de enlaces de terceros);
`fix/` (17 MB) es `SUPERSEDED` porque sus árboles son blobs de la historia y
sus 16 líneas añadidas están en ella.

Reproducciones nuevas: `transcript-full-text-search.json` regenerado byte a
byte con el generador recuperado (`fts.py`); `multilingual-muxing-experiment.json`
regenerado salvo la redacción posterior de `stability_note` (`mux.py`);
`internal-links-full.json` regenerado (ver arriba).

## Filas de grupo

`group-members.tsv.gz` (añadido por `preservation-corrections`, AP-05) lista,
para 205 filas de `inventory.tsv` que agrupan archivos (`/tmp/X (a, b, …)`,
patrones como `*.diff` y las filas de grupo nuevas de AP-09), cada archivo
miembro: `inventory_line`, `group`, `disposition`, `path`, `size`, `sha256`,
`source`. 73 926 archivos:

- 69 691 de las 180 filas de grupo de la segunda pasada, reconstruidos desde
  `/tmp/kr2-work/classified2.tsv` con la misma clave que
  `scripts/second-pass/build_inventory.py` (directorio, disposición, destino o
  «historia Git (blobs)», justificación); cada grupo coincide en número con su
  fila. Muestra de 400 contra `/tmp` del 2026-11-30: 400 iguales en tamaño y
  SHA-256.
- 4 235 de un listado de `/tmp` del 2026-11-30 para las 7 filas de directorio y
  las 6 de patrón de la primera pasada y las filas de grupo nuevas. En las
  filas de directorio de la primera pasada la pertenencia es por directorio
  (**inferencia**); los 19 archivos con fila propia se remiten a ella.

Volumen: decenas de miles de archivos. Se registra el SHA-256 solo de los
11 029 miembros cuya disposición se apoya en el contenido (`INTEGRATED`,
`SUPERSEDED` y miembros no descartados); de los `DISCARDED` (en su mayoría
terceros, construcciones y entornos) solo ruta y tamaño. Comprimido con
`gzip -9 -n` (1,2 MB). Excluida la fila 463 (objetos `.git` de los clones de
`/tmp/ref141` y `/tmp/ref142`): identidad por URL y commit en el inventario de
referencias.

## Artefactos no recuperados (§18)

| Identidad | Investigación | Evidencia disponible | Conocimiento preservado | Reproducción perdida | Reconstrucción |
|---|---|---|---|---|---|
| Registro de una ejecución anterior de la multiplexación (e2.mkv `43f19fc4…`) | `multilingual-muxing` | `stability_note` del JSON publicado; registro de la ejecución retenida | Todo lo publicado; la ejecución retenida está completa | Comparar aquella ejecución concreta | No procede: una nueva ejecución es otra ejecución, no aquella |
| Procedimiento de fusión de `raw-campaign.json` y `raw-extra.json` | `asr-cpu-comparison` | `raw-merged.json` conservado; 24/24 combinaciones iguales a sus entradas | Completo (el resultado de la fusión) | Ninguna para regenerar la evidencia | Podría escribirse una fusión nueva; sería una reconstrucción, no el original, y no se ha generado |
| Órdenes de compilación del anfitrión de SmolChat — **recuperadas** después (AP-01, `preservation-corrections`): `inventory.tsv:509` es ahora `PRESERVED_AS_EVIDENCE` | `smolchat-android-research` | `results/host-build/` (`CMakeCache.txt`, `build.ninja`, registros) | Variables de configuración y órdenes por objeto | Solo la orden literal de `cmake`, reconstruida en el README de la actividad | — |
| `/tmp/tmp2rqu2c3t/populations.json` | `documentation-root-migration` | `documentation-move-checks.json` publicado | Los datos publicados | El archivo temporal intermedio | No procede |
| `/tmp/site` | `documentation-format-migration` | `technical-literals.json` publicado | Las mediciones publicadas | El sitio medido | Construcción reconstruible desde la fuente de los commits citados; sería una nueva construcción |

No se ha generado ningún guion aproximado ni se presenta una reconstrucción
como recuperación exacta.

## Evaluación de ausencia de pérdida (§20)

Sin veredicto absoluto: la evidencia es parcial. Estado tras la segunda pasada.

| Dimensión | Evaluación | Fundamento y límite |
|---|---|---|
| Persistencia | Mejorada, parcial | 587 artefactos propios (142 + 445) pasan a Git; persisten cuando la coordinación integre las ramas. Ningún directorio queda diferido |
| Integridad | Alta para lo conservado | Se conservan medios, entradas y resultados citados; faltan por política pesos, medios y binarios de terceros (identidad por SHA-256) y salidas voluminosas regenerables (SHA-256 en el inventario) |
| Procedencia | Alta | Cada artefacto lleva ruta de origen y SHA-256; lo no conservado lleva la prueba de su disposición (blob, contención medida o regeneración) |
| Localización | Mejorada | Seis actividades nuevas con identidad semántica e índice actualizado; los demás directorios quedan en el inventario con destino |
| Vigencia | Parcial | Los hallazgos de 1.1.0 a 1.3.0 y el espacio del predecesor son históricos; los manifiestos lo indican y remiten a las autoridades |
| Reproducibilidad | Alta para la finalización; parcial para lo demás | Tres evidencias más regeneradas; los guiones de 1.1.0 a 1.3.0 conservan rutas absolutas y no registran el commit exacto; las ejecuciones en Windows no son repetibles sin el Responsable |
| Trazabilidad | Media | Autoridad de destino por actividad; la integración de cada hallazgo individual de los informes de 1.2.1 no se verificó (solo su resumen por identificador en las autoridades) |
| Continuidad | Mejorada | Otro agente puede comprobar identidades con `verify_preserved.py` y rehacer la clasificación con los guiones si `/tmp` sigue disponible |
| Completitud semántica | Parcial | Todos los archivos tienen disposición; los hallazgos dentro de cada informe no reciben disposición individual |
| Independencia | Pendiente | Depende de la integración y publicación; los `.7z` subidos por el Responsable solo existen en esta sesión |

## Limitaciones

- Primera pasada: 77 directorios inventariados solo a nivel de directorio;
  resuelto en la segunda pasada (clasificación por contenido, archivo por
  archivo).
- La contención de líneas mide presencia literal en la historia, no
  equivalencia semántica; las reglas por directorio se escribieron tras
  inspección y su criterio queda en `classify_deferred.py`.
- Las copias de fichas, páginas y README de terceros no se conservan.
- **Descarte por nombre (primera pasada).** `scripts/first-pass/classify_tmp.py`
  (líneas 4–7 y 18–26) dio disposición a los directorios de `/tmp` no tratados
  por actividad según su **nombre** y su remoto Git, sin examinar el
  contenido. 221 filas de directorio de `inventory.tsv` llevan las dos
  justificaciones genéricas que produce por nombre: «Temporal del sistema o
  de herramientas» (158) y «Construcción o salida generada, reconstruible»
  (63); otras 32 «Entorno virtual reconstruible» y 4 «Material de terceros»
  salen de la misma regla. Comprobación por muestra (`preservation-corrections`,
  AP-02): 30 de los 217 directorios aún existentes (excluidos `claude-0` y
  `claude-tool-results`, conversaciones), elegidos con semilla fija; de sus
  3235 archivos, 225 de tipo propio (`.py`, `.rst`, `.md`, `.json`, `.tsv`,
  `.txt`, `.log`…); 217 son blobs del repositorio y 8 no: 6 accesorios de
  pruebas de Thyrox (cadenas localizadas en `/tmp/thyrox-pcr/tests/`) y 2
  variantes Markdown de `uc-01-enqueue` y `business-rules` en árboles de
  prueba (accesorios: **inferencia**). Ningún contenido propio perdido en la
  muestra; el método sigue sin garantizarlo para el resto. Detalle:
  `preservation-corrections/results/name-classification-sample.tsv`.
- Correcciones posteriores a la segunda pasada (AP-01, AP-02, AP-04, AP-05,
  AP-07, AP-08, AP-09): `preservation-corrections/findings/dispositions.md`.
  Las cifras de «Cifras» y «Segunda pasada» son las de la segunda pasada y no
  se reescriben.
