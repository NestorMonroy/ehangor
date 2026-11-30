# Hallazgos — knowledge-recovery (Knowledge Management)

- Rama `ws/knowledge-recovery` desde `process/agent-development-reconciliation`
  (`b76c634`), árbol `/tmp/w143-recovery`. Instrucción 1.4.3, Parte IV
  (§14–§21), §27–§32 y §205. Fecha: 2026-11-30.
- `write_scope`: `.agents/workspace/**` salvo `thyrox-evaluation/`. Nada fuera
  se ha modificado en los commits; lo necesario fuera se entrega como propuesta.

## Hito 1 — Población y registro previo

- Se extrajeron de los seis JSON de experimentos 84 pares (identidad, SHA-256)
  registrados (se excluyen hashes de transcripciones y de archivos de modelos
  por ejecución). Ejecutado.
- Se calcularon los SHA-256 de 10 415 archivos pequeños de `/tmp/exp142`,
  `/tmp/exp141-playback`, `/tmp/ref141/qual-*`, `/tmp/scripts141inf` y
  `/tmp/ref142` (excluidos clones, compilaciones, entornos y HTML) y se
  cruzaron con los registrados. Ejecutado.
- Resultado: los 22 medios propios registrados en los JSON y `wer_paired.py`
  (citado en RST) se localizaron y coinciden; ninguno difiere. Los registros
  no localizados entre los archivos pequeños son binarios, pesos, ruedas y
  hashes de paquetes; los binarios y el VAD comprobados aparte también
  coinciden.
- Las salidas `out/*.json` de `/tmp/exp142` son idénticas a la evidencia
  publicada; la copia de `/tmp/ref141/qual-exp/whisper-cpp-cpu-transcription.json`
  **no** es la publicada: es la salida bruta previa a `finalize_evidence.py`.

## Hito 2 — Reproducción (§205)

- Finalización regenerada byte a byte: ASR, Qwen3-ASR, Model2Vec, whisper.cpp.
- FTS: resultado bruto idéntico y matriz igual.
- Multiplexación: nueva ejecución coherente con la evidencia salvo los 8
  contenedores MKV (previsto por `stability_note`).
- 1.3.0: `path_dependencies.py` (igual salvo `date`) y `anchor_labels.py`
  (`rst-label-map.csv` byte a byte; `summary` y `collisions` iguales).
- Distinción (§205): son *recuperación de medios* con *reproducción parcial*
  (finalización y experimentos sintéticos), no reproducción exacta ni
  independiente de las campañas con modelos, que no se repitieron.

## Hito 3 — Preservación

- 23 actividades con identidad semántica más este inventario; 142 artefactos
  conservados por contenido. La rama añade 196 archivos y 1 938 363 bytes
  (artefactos, manifiestos, README e inventario); el mayor es
  `asr-cpu-comparison/results/raw-merged.json` (302 683 bytes). Ningún archivo
  supera 5 MB.
- Hallazgos de agentes de 1.4.0, 1.4.1 y 1.4.2 conservados en la actividad de
  su autoridad de destino; la fusión de cada frente se comprobó en la historia
  (`origin_commits_in_history` de cada manifiesto). La integración de cada
  hallazgo individual **no** se verificó.
- Borradores RST, filas CSV propuestas y generadores de filas cuyo contenido
  está en las autoridades: `INTEGRATED`, comprobado por igualdad de filas,
  identificadores presentes o contención literal de líneas (cifras en
  `inventory.tsv`). No se copian (§26, §30).
- Escaneo de secretos (tokens, claves, URL con credenciales) sobre todo lo
  conservado: sin hallazgos; solo falsos positivos.

## Hito 4 — Verificación

- Siete gates sobre `ffb0b29` con árbol limpio salvo dos cambios temporales,
  restaurados después: la exclusión de ruff de la propuesta 1 y la vista de
  disposición regenerada (propuesta 2). Resultado: format, lint, types,
  architecture, requirements, docs y tests en verde. Sin la exclusión, `lint`
  y `format` fallan por los guiones conservados (evidencia de que la
  propuesta es necesaria); sin regenerar la vista, `docs` falla con «view out
  of date» (efecto previsto en la asignación).
- `verify_preserved.py`: 24 manifiestos, 142 artefactos, 0 problemas; sobre
  una copia desechable detecta un guion alterado y un hash retirado de la
  evidencia (salida 1).

## Incidencias

- El commit de `reference-inventory` fue rechazado por el hook (asunto de 51
  caracteres) y sus 12 archivos, ya preparados, entraron en el commit
  siguiente, `709f605` («Preserve the independent audit reports»), cuyo
  mensaje no los menciona. No se reescribe la historia (prohibido); el
  contenido es correcto y está completo.
- `ctx142/corr-matrix.txt` (conservado en `independent-audit/findings/`): de
  sus cuatro propuestas de corrección de la matriz, solo una aparece
  literalmente en la autoridad; las otras pueden haberse integrado con otra
  redacción o no: su integración queda sin verificar.

## Propuestas para la coordinación

1. **Exclusión de ruff** (`pyproject.toml`, fuera del alcance): los guiones
   conservados son copias exactas identificadas por SHA-256 y no pueden
   reformatearse; con ellos, `ruff check` da 105 errores y `ruff format`
   reformatearía 5 archivos. Texto exacto:

   ```toml
   extend-exclude = ["doc/_build", "reference-material", "third_party", ".agents/workspace"]
   ```

   en lugar de
   `extend-exclude = ["doc/_build", "reference-material", "third_party"]`.
   Los guiones nuevos de `recovery-inventory/scripts/` pasan `ruff check` y
   `ruff format` con la configuración del proyecto aunque se excluyan.
2. **Vista de disposición**: regenerarla al integrar
   (`document_disposition --output`): cambia porque cuenta las referencias
   desde Markdown de `.agents/workspace/`. No se ha commiteado.
3. **Política de nombres**: dejar escrito en la política del workspace que los
   medios conservados mantienen su nombre original (identidad registrada),
   aunque no sea *kebab-case*.
4. **Citas a `/tmp` en autoridades**: tras integrar, añadir la ubicación
   persistente en estas líneas (los JSON de evidencia no se tocan: sus rutas
   son procedencia):
   - `doc/knowledge-base/research/speech-processing-analysis.rst:10`:
     sustituir «los guiones viven fuera del repositorio
     (``/tmp/exp142/speech/scripts``) y el JSON registra su ruta y su SHA-256»
     por «los guiones se conservan por contenido en
     ``.agents/workspace/asr-cpu-comparison/`` y el JSON registra su ruta
     original y su SHA-256».
   - `doc/knowledge-base/research/inference-qualification-analysis.rst:1288`:
     sustituir «fuera del repositorio, en
     ``/tmp/exp142/qualification/scripts``» por «conservado en
     ``.agents/workspace/inference-qualification-research/scripts/``».
   - `doc/knowledge-base/research/search-and-retrieval-analysis.rst:731`:
     sustituir la viñeta por «**Medios de los experimentos:** conservados en
     ``.agents/workspace/search-and-retrieval-research/``,
     ``transcript-full-text-search/`` y ``model2vec-batch-order/``».
   - `doc/knowledge-base/research/multimedia-playback-analysis.rst:1339`,
     `smolchat-android-analysis.rst:914` y
     `search-and-retrieval-analysis.rst:143, 279, 356, 495`: añadir la
     carpeta del workspace correspondiente junto a la ruta temporal.
5. **Registro de ejecuciones**: anotar en RUN-1.4.3 la actividad
   `knowledge-recovery`, sus cifras (`recovery-inventory/README.md`) y la
   incidencia del commit `709f605`.
6. **Disposiciones**: adoptar en la coordinación de agentes los identificadores
   de `recovery-inventory/README.md` («Disposiciones») o indicar los vigentes
   para renombrarlos aquí.
7. **Segunda pasada antes de perder la VM**: 77 directorios de instrucciones
   anteriores quedan `DEFERRED` sin examen individual. Prioridad por indicios
   de medios propios: `ev121*`, `ev110`, `ev111*`, `obl`, `obl130`,
   `audit-abc-scripts`, `audit-de`, `auditf*`, `inv130`, `md140`, `qmd-*`,
   `t42-evidence`, `closure*`, `corr-scripts`, `reqa-*`, `pilot130`. Y
   decidir sobre lo diferido de la 1.3.0 (`internal-links-full.json`, 1,1 MB;
   comparaciones por lote; `fix/`, 17 MB).
8. **Árboles de trabajo de otras actividades** (`/tmp/w143-*`): no se tocaron;
   su trabajo no integrado lo protege la coordinación (§10).

## Qué falta

- Disposición individual de los hallazgos dentro de cada archivo de hallazgos.
- Reproducción de `documentation_baseline.py` y de las campañas con modelos.
