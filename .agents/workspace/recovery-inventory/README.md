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
| `findings/knowledge-recovery.md` | Hallazgos de la actividad, incidencias y propuestas para la coordinación |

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

Filas de `inventory.tsv`: 594.

| Disposición | Artefactos (filas con actividad) | Directorios de /tmp sin actividad | Total |
|---|---:|---:|---:|
| `PRESERVED_AS_EVIDENCE` | 142 | 0 | 142 |
| `INTEGRATED` | 27 | 0 | 27 |
| `SUPERSEDED` | 15 | 0 | 15 |
| `DISCARDED` | 43 | 278 | 321 |
| `DEFERRED` | 7 | 77 | 84 |
| `NOT_RECOVERED` | 5 | 0 | 5 |
| `UNVERIFIABLE` | 0 | 0 | 0 |
| `PENDING_INTEGRATION` | 0 | 0 | 0 |

Una fila de directorio agrupa todo su contenido; las cifras no son
comparables entre ambas columnas.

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

## Artefactos no recuperados (§18)

| Identidad | Investigación | Evidencia disponible | Conocimiento preservado | Reproducción perdida | Reconstrucción |
|---|---|---|---|---|---|
| Registro de una ejecución anterior de la multiplexación (e2.mkv `43f19fc4…`) | `multilingual-muxing` | `stability_note` del JSON publicado; registro de la ejecución retenida | Todo lo publicado; la ejecución retenida está completa | Comparar aquella ejecución concreta | No procede: una nueva ejecución es otra ejecución, no aquella |
| Procedimiento de fusión de `raw-campaign.json` y `raw-extra.json` | `asr-cpu-comparison` | `raw-merged.json` conservado; 24/24 combinaciones iguales a sus entradas | Completo (el resultado de la fusión) | Ninguna para regenerar la evidencia | Podría escribirse una fusión nueva; sería una reconstrucción, no el original, y no se ha generado |
| Órdenes de compilación del anfitrión de SmolChat | `smolchat-android-research` | Registros de ejecución conservados; procedimiento descrito en la autoridad | Resultados y procedimiento descriptivo | La orden exacta | Reconstruible desde el CMakeLists del sujeto en su revisión; sería reconstrucción |
| `/tmp/tmp2rqu2c3t/populations.json` | `documentation-root-migration` | `documentation-move-checks.json` publicado | Los datos publicados | El archivo temporal intermedio | No procede |
| `/tmp/site` | `documentation-format-migration` | `technical-literals.json` publicado | Las mediciones publicadas | El sitio medido | Construcción reconstruible desde la fuente de los commits citados; sería una nueva construcción |

No se ha generado ningún guion aproximado ni se presenta una reconstrucción
como recuperación exacta.

## Evaluación de ausencia de pérdida (§20)

Sin veredicto absoluto: la evidencia es parcial.

| Dimensión | Evaluación | Fundamento y límite |
|---|---|---|
| Persistencia | Mejorada, parcial | 142 artefactos propios pasan a Git en `ws/knowledge-recovery`; persisten solo cuando la coordinación integre la rama. 77 directorios quedan diferidos sin examen individual |
| Integridad | Alta para los experimentos de la población | Los medios registrados y las entradas brutas que regeneran la evidencia están completos; faltan los pesos y audio de terceros por política (recuperables por URL, revisión y SHA-256) |
| Procedencia | Alta para los experimentos; media para hallazgos | Cada artefacto lleva su ruta de origen, SHA-256 y commits de origen comprobados en la historia; los hallazgos conservan su procedencia declarada, no verificada línea a línea |
| Localización | Mejorada | Una carpeta por actividad con identidad semántica, índice en `.agents/workspace/README.md` y este inventario; depende de que la coordinación integre el índice |
| Vigencia | Parcial | Los manifiestos distinguen instrucción y ejecución de origen; los hallazgos son históricos y no se marcan como vigentes; su contenido canónico está en las autoridades |
| Reproducibilidad | Alta para la finalización; no comprobada para la inferencia | Seis evidencias regeneradas o reproducidas; las campañas con modelos no se repitieron (§205) y sus guiones conservan rutas absolutas de `/tmp` |
| Trazabilidad | Media | Cada actividad declara autoridades de destino; la integración de cada hallazgo individual no se verificó, solo la fusión de su frente |
| Continuidad | Mejorada | Otro agente puede regenerar la evidencia y comprobar identidades con `verify_preserved.py` sin repetir la investigación |
| Completitud semántica | Parcial | Todos los artefactos identificados tienen disposición; los hallazgos dentro de cada archivo de hallazgos no reciben disposición individual en esta actividad |
| Independencia | Pendiente | Lo conservado sobrevivirá a la VM cuando la rama se integre y publique; lo diferido y lo descartado no |

## Limitaciones

- Las poblaciones de instrucciones 1.0.0 a 1.2.x y gran parte de la 1.3.0
  (77 directorios) se inventarían solo a nivel de directorio, como `DEFERRED`.
- La clasificación de directorios es por nombre y remoto Git, no por contenido.
- Las copias de fichas, páginas y README de terceros no se conservan.
