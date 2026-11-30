"""Metadatos por actividad para los manifiestos del workspace (herramienta de la recuperación)."""

EXP = "doc/quality/experiments/"
KB = "doc/knowledge-base/research/"
RUN = {"base_branch": "process/agent-development-reconciliation", "base_commit": "b76c634",
       "branch": "ws/knowledge-recovery", "worktree": "/tmp/w143-recovery"}

COMMON_REC = ("Leer README.md y manifest.json; comprobar los SHA-256 de 'artifacts' con "
              "'.agents/workspace/recovery-inventory/scripts/verify_preserved.py'; las rutas "
              "/tmp de 'origin' ya no existen tras la desaparición de la VM y solo identifican "
              "la procedencia.")

A = {}

A["asr-cpu-comparison"] = dict(
    kind="experiment",
    title="Comparación de ASR en CPU (whisper.cpp, Moonshine, sherpa-onnx)",
    objective="Medir error, memoria, CPU y carga de varias combinaciones ASR en CPU sobre habla leída corta en inglés y español y sobre un archivo largo con y sin VAD; reproducir el resultado de whisper.cpp anterior.",
    origin_git={"research_branch": "research/model-resources-and-native-integration", "front": "ws/speech",
                "front_merge": "4889794", "evidence_commit": "0b0d056", "run_date_utc": "2026-11-29"},
    provenance={"instruction": "1.4.2", "sections": ["100-105"], "agent": "speech", "execution": "RUN-1.4.2"},
    published=[EXP + "asr-cpu-comparison.json"],
    authorities=[KB + "speech-processing-analysis.rst", KB + "inference-qualification-analysis.rst"],
    references=[
        {"kind": "runtime", "name": "whisper.cpp", "url": "https://github.com/ggml-org/whisper.cpp", "revision": "79b11911d9d38c4be2fc7dc8b4efeff3324c090f", "license": "MIT", "binary_sha256": "e0b7151559a847df88c7ede14da98e0cf43ae632b51787a473bbc088cf43872b"},
        {"kind": "runtime", "name": "moonshine-voice 0.1.6 (wheel)", "url": "https://github.com/moonshine-ai/moonshine", "revision": "d8d8fa29d05ca67441a7719e70099f9f48917a93", "license": "MIT", "sha256": "04e438f393af3f963ac7988204f379d04a9c8949801595cab4bd68a7ceedf6c7"},
        {"kind": "runtime", "name": "sherpa-onnx 2.0.3 (wheels)", "license": "Apache-2.0", "sha256": ["fd9ae354b544781399efb3302d5a822627b8be3971ea7671198af490dbb38408", "3c4e54ed9ac03ef8cc9b7340dc18a1203017bdd0e4ecc9923562560006d881e0"]},
        {"kind": "corpus", "name": "MLS spanish/test", "url": "https://huggingface.co/datasets/facebook/multilingual_librispeech", "revision": "2e83e61823b4c47dcbcb1980bb88601274127609", "license": "CC BY 4.0", "parquet_sha256": "ffc32cb4a2d015c9b812a3c1dab3b60d4ea3fd01e3c3f8c9631fd51b730c99f3", "stream_sha256": {"es": "7ee4ccfaa68d03fc5bb488d232315f34d545e90564f947dfda941c75f071bf66", "es-long": "0d754688dcc129a5d14546b73b0f5957cacfd28944bdadb78ec28f61808fef7a"}, "preparation": ["scripts/prepare_spanish_audio.py", "scripts/prepare_long_spanish.py"]},
        {"kind": "corpus", "name": "LibriSpeech dev-clean, hablante 1272 (corpus de whisper-cpp-cpu-transcription)", "license": "CC BY 4.0", "stream_sha256": "052852e6cfea635451498cea71d3b6285719a9fa697656420e3a16d7459bcae9", "activity": "whisper-cpp-cpu-transcription"},
        {"kind": "models", "name": "pesos ggml, Moonshine, Zipformer, Parakeet, Silero VAD", "note": "URL con revisión, licencia y SHA-256 por archivo en provenance.models y runs[].model_files del JSON publicado"},
    ],
    dependencies=["Python 3.13 con numpy, sherpa_onnx 2.0.3 y moonshine_voice 0.1.6", "binario whisper-cli de whisper-cpp-cpu-transcription", "ffmpeg 6.1.1 (conversión de audio)"],
    conditions="VM Linux x86_64 compartida, 2 vCPU Xeon 2.10 GHz, 8 GiB sin swap, Ubuntu 24.04.5; 3 repeticiones por combinación, proceso nuevo por repetición, OMP_WAIT_POLICY=PASSIVE; repeticiones contaminadas por CPU ajena registradas (environment y method del JSON publicado).",
    reproduce=[
        "Regenerar la evidencia publicada sin modelos: `python3 -I scripts/finalize_campaign.py results/raw-merged.json configuration/campaign.json configuration/provenance.json <salida>.json` y comparar con `doc/quality/experiments/asr-cpu-comparison.json` (byte a byte idéntico en esta recuperación).",
        "Repetir la campaña: preparar los corpus con `prepare_spanish_audio.py` y `prepare_long_spanish.py` (manifiestos en `configuration/`), obtener pesos y ruedas por URL con revisión comprobando el SHA-256 del JSON publicado y ejecutar `run_asr_campaign.py` (driver) que lanza `asr_worker.py` por repetición. Los guiones contienen rutas absolutas de `/tmp/exp142/speech` que deben adaptarse.",
    ],
    limitations=[
        "raw-merged.json reúne raw-campaign.json (23 combinaciones) y raw-extra.json (1); las 24 combinaciones son idénticas a las de los originales y los campos de cabecera son los de raw-campaign.json (raw-extra.json difería solo en date_utc = 2026-11-29T22:29:27+00:00). El procedimiento de fusión no se conservó como guion.",
        "No se versionan audio, pesos, ruedas ni entorno virtual (recuperables por URL, revisión y SHA-256).",
    ],
    notes="El JSON publicado es la evidencia canónica; aquí solo están sus medios de producción.",
)

A["qwen3-asr-transcription"] = dict(
    kind="experiment",
    title="Transcripción con Qwen3-ASR 0.6B en llama.cpp (CPU)",
    objective="Comprobar si Qwen3-ASR 0.6B (GGUF + proyector de audio que usa Off Grid AI) transcribe los corpus de la campaña ASR en CPU con los límites de Off Grid AI y qué ocurre por encima de unos 236 s con y sin VAD.",
    origin_git={"research_branch": "research/model-resources-and-native-integration", "front": "ws/experiments", "front_merge": "57e6ed1", "evidence_commit": "82a47b9", "run_date_utc": "2026-11-29"},
    provenance={"instruction": "1.4.2", "sections": ["39", "102-104", "188"], "agent": "experiments", "execution": "RUN-1.4.2"},
    published=[EXP + "qwen3-asr-cpu-transcription.json"],
    authorities=[KB + "speech-processing-analysis.rst"],
    references=[
        {"kind": "runtime", "name": "llama.cpp (llama-server, llama-mtmd-cli)", "url": "https://github.com/ggml-org/llama.cpp", "revision": "918fe468dbaae80bcdaf975c1b368023f2578ead", "license": "MIT", "binaries_sha256": {"llama-server": "8f9e336731b1e2c3f1f9775816a186608c1d7c4a2ae911f6bc5297f1b3cce567", "llama-mtmd-cli": "4f8dee0e019bc62b5a9aaa6cc968ca8d8c46b1c09fad88ce4e1a2cadd154f3f1"}},
        {"kind": "model", "name": "ggml-org/Qwen3-ASR-0.6B-GGUF", "url": "https://huggingface.co/ggml-org/Qwen3-ASR-0.6B-GGUF", "revision": "b98bf4381df3b400b929dcaff0dc83b6dafe221b", "license": "apache-2.0", "sha256": {"Qwen3-ASR-0.6B-Q8_0.gguf": "05c9e10cecb37f6fc0cac0e786195dba82f12c15021f0b8a09473dbf3b6f090d", "mmproj-Qwen3-ASR-0.6B-Q8_0.gguf": "3b5e371a03e7d14bc1b5a66f38ff3c5eec3a99b3f96deb72b3814da9adafb16d"}},
        {"kind": "reference-code", "name": "Off Grid AI src/services/qwenAsrEngine.ts", "revision": "25ed01f844eb7dbf1ff8cb2a267862e40e2b7b90"},
        {"kind": "corpus", "name": "corpus en, es y es-long de asr-cpu-comparison", "activity": "asr-cpu-comparison"},
    ],
    dependencies=["llama.cpp compilado en la revisión indicada (orden cmake en provenance.runtime.build del JSON publicado)", "scripts/run_asr_campaign.py de asr-cpu-comparison (funciones de normalización y tasas, cargado por ruta)", "Silero VAD (SHA-256 a35ebf52…) para vad_segment.py"],
    conditions="Misma VM que asr-cpu-comparison; 3 repeticiones con llama-server nuevo por repetición; carga media registrada antes y después.",
    reproduce=[
        "Regenerar la evidencia publicada sin modelos: `python3 -I scripts/finalize_qwen3_asr.py results/raw-qwen3-asr.json <salida>.json` y comparar con el JSON publicado (byte a byte idéntico en esta recuperación).",
        "Repetir la ejecución: compilar llama.cpp, descargar los GGUF por revisión y comprobar SHA-256, ajustar las rutas de `configuration/qwen3-asr-config.json` y ejecutar `run_qwen3_asr.py`; `vad_segment.py` produce los segmentos del caso con VAD.",
    ],
    limitations=["Los segmentos de audio VAD (derivados de MLS) y los pesos no se versionan; se regeneran con vad_segment.py y las URL.", "findings/experiments-agent.md cubre también model2vec-batch-order."],
)

A["model2vec-batch-order"] = dict(
    kind="experiment",
    title="Orden de lotes en StaticModel::encode (Model2Vec, Sentence-Embeddings-Android)",
    objective="Comprobar si StaticModel::encode devuelve los embeddings de un lote en el orden de entrada (hallazgo SR-12 del análisis de búsqueda y recuperación).",
    origin_git={"research_branch": "research/model-resources-and-native-integration", "front": "ws/experiments", "front_merge": "57e6ed1", "evidence_commit": "ac6a526", "run_date_utc": "2026-11-29"},
    provenance={"instruction": "1.4.2", "sections": ["188"], "agent": "experiments", "execution": "RUN-1.4.2"},
    published=[EXP + "model2vec-batch-order.json"],
    authorities=[KB + "search-and-retrieval-analysis.rst"],
    references=[
        {"kind": "subject", "name": "Sentence-Embeddings-Android", "url": "https://github.com/shubham0204/Sentence-Embeddings-Android", "revision": "3945171c033e9369f340bed1b82aa118ac4f0dda", "license": "Apache-2.0", "file_under_test": "rs-model2vec/src/static_model.rs"},
        {"kind": "model", "name": "minishlab/potion-base-8M", "url": "https://huggingface.co/minishlab/potion-base-8M", "revision": "bf8b056651a2c21b8d2565580b8569da283cab23", "license": "MIT", "sha256": {"model.safetensors": "f65d0f325faadc1e121c319e2faa41170d3fa07d8c89abd48ca5358d9a223de2", "tokenizer.json": "e67e803f624fb4d67dea1c730d06e1067e1b14d830e2c2202569e3ef0f70bb50"}},
    ],
    dependencies=["rustc/cargo 1.97.0", "clon del sujeto en la revisión indicada en la ruta que fija main.rs mediante #[path] (/tmp/ref142/Sentence-Embeddings-Android)"],
    conditions="VM compartida 2 vCPU; 200 llamadas por caso; un proceso por número de hilos rayon (1, 2, 4).",
    reproduce=[
        "Regenerar la evidencia publicada: copiar `results/threads-*.json` a `/tmp/exp142/experiments/runs/m2v/` (ruta fija en el guion) y ejecutar `python3 -I scripts/finalize_m2v.py <salida>.json` (byte a byte idéntico en esta recuperación).",
        "Repetir: clonar el sujeto en la revisión, ajustar la ruta #[path] de `scripts/harness/src/main.rs`, `cargo build --release` con el Cargo.lock conservado y ejecutar el binario con 1, 2 y 4 hilos sobre el modelo descargado por revisión.",
    ],
    limitations=["finalize_m2v.py no tiene SHA-256 registrado en el JSON publicado: su identidad se demuestra solo porque regenera exactamente ese JSON.", "results/potion-base-8m-commits.txt es la lista de revisiones consultada para la observación lateral sobre los pesos incluidos en el sujeto."],
)

A["multilingual-muxing"] = dict(
    kind="experiment",
    title="Multiplexación multilingüe con FFmpeg (pistas de audio y subtítulos)",
    objective="Observar con material sintético qué operaciones de contenedor (MKV, MP4) conservan pistas de audio y subtítulos sin recodificar, con estilos, bilingüe, desfase, remultiplexación y el postprocesador de yt-dlp.",
    origin_git={"research_branch": "research/model-resources-and-native-integration", "front": "ws/product-platform y ws/corrections", "evidence_commit": "4e1e386 (alta), 81ce94b (última modificación)", "baseline_run": "research/multimedia-and-local-inference, ws/playback (f651134)"},
    provenance={"instruction": "1.4.2 (ejecución extendida); 1.4.1 (ejecución base)", "sections": ["117-119 (1.4.2)", "46-48 (1.4.1)"], "agent": "product-platform; playback", "execution": "RUN-1.4.2; RUN-1.4.1"},
    published=[EXP + "multilingual-muxing-experiment.json"],
    authorities=[KB + "multimedia-playback-analysis.rst"],
    references=[{"kind": "tool", "name": "ffmpeg/ffprobe 6.1.1-3ubuntu5 (sistema)"}, {"kind": "tool", "name": "yt-dlp 2026.11.23 del entorno del proyecto (solo E8)"}],
    dependencies=["ffmpeg y ffprobe 6.1.1 con libx264 y libass", "Python con yt_dlp para E8"],
    conditions="Material sintético generado por el propio run.sh (lavfi y subtítulos escritos en el guion); sin red.",
    reproduce=[
        "`bash scripts/run.sh <carpeta-vacía> <python-con-yt_dlp> > experiment.log` y comparar con `results/extended-run/experiment.log` y con inputs_sha256, outputs_sha256 e input_packet_sha256 del JSON publicado.",
        "La ejecución base (1.4.1) no tiene guion: sus órdenes están en el §6 de multimedia-playback-analysis.rst y su registro en results/baseline-run/.",
    ],
    limitations=["Los SHA-256 de contenedores MKV cambian entre ejecuciones (metadatos del multiplexor); los hashes de paquetes y de salidas MP4/SRT son estables (stability_note del JSON publicado; confirmado en esta recuperación).", "El registro de una ejecución anterior de la 1.4.2 (e2.mkv 43f19fc4…) no se conservó (stability_note)."],
)

A["transcript-full-text-search"] = dict(
    kind="experiment",
    title="Búsqueda de texto completo en segmentos de transcripción (SQLite FTS5)",
    objective="Comprobar si un segmento temporizado se localiza con su instante sin LLM, con tres tokenizadores FTS5 sobre un corpus sintético es/ru/zh/en.",
    origin_git={"research_branch": "research/model-resources-and-native-integration", "front": "ws/retrieval y ws/corrections", "evidence_commit": "20c4fe5", "run_date_utc": "2026-11-29"},
    provenance={"instruction": "1.4.2", "sections": ["126"], "agent": "retrieval", "execution": "RUN-1.4.2"},
    published=[EXP + "transcript-full-text-search.json"],
    authorities=[KB + "search-and-retrieval-analysis.rst"],
    references=[],
    dependencies=["Python 3.13.18 con sqlite3 3.53.1 (FTS5, tokenizador trigram)"],
    conditions="Corpus sintético de 10 segmentos escrito en el propio guion; sin contenido de terceros.",
    reproduce=["`python3 -I scripts/fts_segments.py > fts-result.json` y comparar con `results/fts-result.json` (SHA-256 f09a5c8c… registrado en el JSON publicado; idéntico en esta recuperación) y con la matriz `results.matrix` del JSON publicado."],
    limitations=["fts-evidence.json (resumen intermedio) se conserva porque su SHA-256 está registrado; el JSON publicado es la copia durable y no se regenera con un guion conservado."],
)

A["whisper-cpp-cpu-transcription"] = dict(
    kind="experiment",
    title="Transcripción con whisper.cpp en CPU (tiny.en, base.en)",
    objective="Comprobar si una compilación fijada de whisper.cpp transcribe un flujo inglés corto de uso permitido en CPU Linux y con qué carga, RTF, RSS, error y cancelación.",
    origin_git={"research_branch": "research/multimedia-and-local-inference", "front": "ws/qualification", "front_merge": "c933494", "evidence_commit": "3d15d17", "run_date_utc": "2026-11-29"},
    provenance={"instruction": "1.4.1", "sections": ["104"], "agent": "qualification", "execution": "RUN-1.4.1"},
    published=[EXP + "whisper-cpp-cpu-transcription.json"],
    authorities=[KB + "inference-qualification-analysis.rst"],
    references=[
        {"kind": "runtime", "name": "whisper.cpp", "url": "https://github.com/ggml-org/whisper.cpp", "revision": "79b11911d9d38c4be2fc7dc8b4efeff3324c090f", "license": "MIT", "binary_sha256": "e0b7151559a847df88c7ede14da98e0cf43ae632b51787a473bbc088cf43872b"},
        {"kind": "models", "name": "ggml-tiny.en.bin, ggml-base.en.bin", "url": "https://huggingface.co/ggerganov/whisper.cpp", "revision": "5359861c739e955e79d9a303bcbc70fb988958b1", "license": "MIT", "sha256": {"ggml-tiny.en.bin": "921e4cf8686fdd993dcd081a5da5b6c365bfde1162e72b08d75ac75289920b1f", "ggml-base.en.bin": "a03779c86df3323075f5e796cb2ce5029f00ec8869eee3fdfb897afe36c6d002"}},
        {"kind": "corpus", "name": "LibriSpeech dev-clean, hablante 1272, diez enunciados", "obtained_from": "edge-llm-bench evaldata/asr/librispeech-dev-clean-1272-82s", "revision": "76711d45aee03541835a02cb1624cbbb3d112c31", "license": "CC BY 4.0", "stream_sha256": "052852e6cfea635451498cea71d3b6285719a9fa697656420e3a16d7459bcae9", "parts_sha256": "provenance.audio.parts del JSON publicado", "preparation": "scripts/prepare_audio.py"},
    ],
    dependencies=["clon de whisper.cpp en la revisión y compilación cmake (provenance.runtime.build del JSON publicado)", "manifest.json de edge-llm-bench en la revisión indicada (lo lee finalize_evidence.py)"],
    conditions="VM Linux x86_64, 2 vCPU, 2 hilos, 3 repeticiones por modelo; caché de páginas caliente tras la primera.",
    reproduce=[
        "Regenerar la evidencia publicada: `python3 -I scripts/finalize_evidence.py results/raw-run.json <salida>.json scripts/prepare_audio.py scripts/run_whisper_experiment.py scripts/finalize_evidence.py` con el manifiesto de edge-llm-bench, el clon de whisper.cpp y el binario en las rutas fijas del guion (byte a byte idéntico en esta recuperación, con los guiones en sus rutas originales).",
        "Repetir: `prepare_audio.py` concatena los diez WAV del manifiesto; `run_whisper_experiment.py` ejecuta whisper-cli tres veces por modelo y escribe el JSON bruto.",
    ],
    limitations=["results/raw-run.json es la salida bruta de run_whisper_experiment.py (antes de finalize_evidence.py); en /tmp se llamaba whisper-cpp-cpu-transcription.json y se renombra para no confundirlo con la evidencia publicada.", "finalize_evidence.py escribe en el JSON la ruta de los guiones que recibe; regenerar con otras rutas cambia esos campos."],
)

A["inference-qualification-research"] = dict(
    kind="research",
    title="Cualificación de inferencia (metodología, corpus de referencia, análisis pareado)",
    objective="Conservar los medios propios de la investigación de cualificación que no están en la autoridad: el análisis pareado de WER y la identidad de las fichas de corpus consultadas.",
    origin_git={"fronts": ["ws/qualification (research/multimedia-and-local-inference, c933494)", "ws/qualification (research/model-resources-and-native-integration, fc91f2a)"]},
    provenance={"instruction": "1.4.1; 1.4.2", "sections": ["98-105 (1.4.1)", "106-112 (1.4.2)"], "agent": "qualification", "execution": "RUN-1.4.1; RUN-1.4.2"},
    published=[EXP + "whisper-cpp-cpu-transcription.json"],
    authorities=[KB + "inference-qualification-analysis.rst"],
    references=[{"kind": "dataset-cards", "name": "fichas y páginas de corpus consultadas el 2026-11-29 hacia las 20:55 UTC", "note": "results/dataset-card-hashes.txt lista prefijos de SHA-256 (16 hex) de 37 copias; las copias son contenido de terceros y no se versionan; licencias y revisiones integradas en el §18 de la autoridad"}],
    dependencies=["Python 3 (biblioteca estándar)"],
    conditions="Análisis sin nueva ejecución de modelos sobre las transcripciones conservadas en whisper-cpp-cpu-transcription.json.",
    reproduce=["`wer_paired.py` (SHA-256 45b48b75…332a5e citado en el análisis de cualificación) produce paired.json a partir de las transcripciones y la referencia del manifiesto; contiene rutas absolutas de /tmp que deben adaptarse."],
    limitations=["Las copias de fichas (cards/, pages/) no se conservan: contenido de terceros; solo sus prefijos de hash."],
)

A["smolchat-android-research"] = dict(
    kind="research",
    title="SmolChat-Android: lector GGUF, variantes de CPU y ciclo de vida nativo",
    objective="Conservar el arnés propio y los registros de los experimentos aislados (lector GGUF con GGUF sintéticos, getContextSizeUsed sin modelo, plantilla con emoji) del análisis de SmolChat-Android.",
    origin_git={"research_branch": "research/model-resources-and-native-integration", "front": "ws/smolchat-native", "front_merge": "144b358"},
    provenance={"instruction": "1.4.2", "sections": ["58-74", "88-90"], "agent": "smolchat-native", "execution": "RUN-1.4.2"},
    published=[],
    authorities=[KB + "smolchat-android-analysis.rst", KB + "model-residency-and-memory-analysis.rst"],
    references=[
        {"kind": "subject", "name": "SmolChat-Android", "url": "https://github.com/shubham0204/SmolChat-Android", "revision": "af1ad0a686a4fea8bd4d0f7bc05995a11c219fd3", "note": "submódulos llama.cpp 0ec4027 y cpu_features 4539c9b (identidades completas en la autoridad)"},
    ],
    dependencies=["JDK", "GCC/CMake del anfitrión", "copia de smollm/src/main/cpp del sujeto y sus submódulos (no se versionan)"],
    conditions="Anfitrión x86_64; sin SDK ni NDK de Android; stubs de log de Android hacia stderr.",
    reproduce=["Generar los GGUF sintéticos con `make_gguf.py`, compilar libggufreader y libsmollm del sujeto para el anfitrión con el stub `scripts/harness/stubs/include/android/log.h`, compilar las clases Java del arnés y ejecutar `java -cp … io.shubham0204.smollm.GGUFReader <lib> <gguf>`; comparar con results/run-*.log."],
    limitations=["La orden exacta de compilación del anfitrión no se conservó como guion (solo los registros de configuración y construcción, no versionados); el procedimiento está descrito en la autoridad (§ «Experimentos ejecutados»).", "Los registros hs_err de la JVM no se conservan (incluyen el entorno del proceso); el fallo SIGSEGV está en results/run-smollm.log."],
)

A["search-and-retrieval-research"] = dict(
    kind="research",
    title="Búsqueda y recuperación: metadatos GGUF del modelo integrado y SmolVectorDB",
    objective="Conservar el lector GGUF propio, el arnés de SmolVectorDB (desbordamiento detectado con ASan) y sus salidas.",
    origin_git={"research_branch": "research/model-resources-and-native-integration", "front": "ws/retrieval", "front_merge": "1d63359"},
    provenance={"instruction": "1.4.2", "sections": ["44-46", "87", "91", "97", "126"], "agent": "retrieval", "execution": "RUN-1.4.2"},
    published=[],
    authorities=[KB + "search-and-retrieval-analysis.rst"],
    references=[{"kind": "subject", "name": "SmolChat-Android smolvectordb/VectorDB.cpp", "note": "incluido por ruta, SHA-256 0cc46a30… citado en la autoridad"}, {"kind": "model", "name": "all-MiniLM-L6-v2-Q8_0.gguf de Off Grid AI (iOS)", "revision": "OGAM 25ed01f844eb7dbf1ff8cb2a267862e40e2b7b90"}],
    dependencies=["Python 3 (gguf_meta.py)", "g++ con -fsanitize=address"],
    conditions="Anfitrión x86_64.",
    reproduce=["`python3 -I scripts/gguf_meta.py <gguf>` → results/minilm-gguf-meta.json.", "Compilar `scripts/smolvectordb/harness.cpp` con `g++ -fsanitize=address` incluyendo VectorDB.cpp del sujeto por ruta y comparar con results/smolvectordb-run-asan.log; `harness_padded.cpp` es la variante con búfer completo (results/smolvectordb-run-padded.log)."],
    limitations=["Los binarios del arnés no se conservan (reconstruibles).", "Las copias de README de referencias visuales (CLIP, Depth-Anything, Segment-Anything) no se conservan: contenido de terceros."],
)

FIND = dict(kind="findings")

A["off-grid-ai-research"] = dict(FIND,
    title="Off Grid AI (OGAM): plataforma y recursos de modelos",
    objective="Conservar los hallazgos operativos de los frentes ogam-platform y ogam-resources.",
    origin_git={"research_branch": "research/model-resources-and-native-integration", "fronts": {"ws/ogam-platform": "4a50bf7", "ws/ogam-resources": "b0fafaf"}},
    provenance={"instruction": "1.4.2", "sections": ["22-31", "41", "56", "Parte IX"], "agent": "ogam-platform; ogam-resources", "execution": "RUN-1.4.2"},
    authorities=[KB + "off-grid-ai-analysis.rst", KB + "model-residency-and-memory-analysis.rst"])
A["linked-device-execution-research"] = dict(FIND,
    title="Ejecución en dispositivos vinculados (OGAM Personal Mesh, servidor de SmolChat)",
    objective="Conservar los hallazgos operativos del frente linked-devices.",
    origin_git={"research_branch": "research/model-resources-and-native-integration", "fronts": {"ws/linked-devices": "92a8815"}},
    provenance={"instruction": "1.4.2", "sections": ["52-54", "75-80", "147"], "agent": "linked-devices", "execution": "RUN-1.4.2"},
    authorities=[KB + "linked-device-execution-analysis.rst"])
A["model-artifact-acquisition-research"] = dict(FIND,
    title="Adquisición de artefactos de modelos",
    objective="Conservar los hallazgos operativos del frente model-acquisition.",
    origin_git={"research_branch": "research/model-resources-and-native-integration", "fronts": {"ws/model-acquisition": "0362dae"}},
    provenance={"instruction": "1.4.2", "sections": ["47-51", "83-84"], "agent": "model-acquisition", "execution": "RUN-1.4.2"},
    authorities=[KB + "model-artifact-acquisition-analysis.rst"])
A["multimedia-and-multiplatform-research"] = dict(FIND,
    title="Reproducción multimedia y organización multiplataforma",
    objective="Conservar los hallazgos operativos de los frentes playback y multiplatform (primera investigación) y product-platform (ampliación).",
    origin_git={"fronts": {"ws/playback": "f651134", "ws/multiplatform": "d1714ff", "ws/product-platform": "c8520d2"}},
    provenance={"instruction": "1.4.1; 1.4.2", "sections": ["Partes VIII-X (1.4.1)", "Partes XXI-XXII (1.4.2)"], "agent": "playback; multiplatform; product-platform", "execution": "RUN-1.4.1; RUN-1.4.2"},
    authorities=[KB + "multimedia-playback-analysis.rst", KB + "multiplatform-organization-analysis.rst"])
A["on-device-inference-research"] = dict(FIND,
    title="Inferencia local y aplicaciones de IA local",
    objective="Conservar los hallazgos operativos de inference, ai-apps, vbp y coverage y los guiones propios de adquisición y verificación de referencias.",
    origin_git={"fronts": {"ws/inference": "dc15bc1", "ws/ai-apps": "494d352", "ws/vbp": "e92d985", "ws/coverage": "8bb9a89"}},
    provenance={"instruction": "1.4.1; 1.4.2", "sections": ["Parte V, XI-XVII (1.4.1)", "92-99 (1.4.2)"], "agent": "inference; ai-apps; vbp; coverage", "execution": "RUN-1.4.1; RUN-1.4.2"},
    authorities=[KB + "on-device-inference-analysis.rst", KB + "local-ai-applications-analysis.rst", KB + "voiceblueprintpro-analysis.rst"],
    reproduce=["`scripts/clone.sh <nombre> <url> <rutas…>` hizo los clones dispersos de /tmp/ref141 (identidades en el inventario de referencias); `hfcards.py` y `hfverify.py` consultan la API de Hugging Face (fichas, licencias, SHA-256 de blobs). Requieren red."])
A["domain-and-requirements-analysis"] = dict(FIND,
    title="Análisis de negocio, dominio y requisitos",
    objective="Conservar los hallazgos operativos de los frentes business, requirements, current-state y domain (visión y dominio), conceptual y functional (multimedia e inferencia local) y domain (investigación diferencial).",
    origin_git={"fronts": {"ws/business": "9ff4242", "ws/requirements": "5dc917c", "ws/domain (analysis)": "c14baba", "ws/conceptual": "671675a", "ws/functional": "bafdf53", "ws/domain (research)": "b5ca55a"}, "read_only": ["current-state"]},
    provenance={"instruction": "1.4.0; 1.4.1; 1.4.2", "agent": "business; requirements; current-state; domain; conceptual; functional", "execution": "RUN-1.4.0; RUN-1.4.1; RUN-1.4.2"},
    authorities=["doc/analysis/domain-model.rst", "doc/analysis/domain-dictionary.rst", "doc/analysis/capabilities.rst", "doc/analysis/processes.rst", "doc/requirements/traceability.rst", "doc/requirements/business-rules.rst", "doc/requirements/functional-requirements.rst", "doc/requirements/requirements-analysis.rst"])
A["compliance-reconciliation"] = dict(FIND,
    title="Reconciliación de obligaciones (matriz de cumplimiento)",
    objective="Conservar los hallazgos operativos de los frentes obligations. Los generadores de filas no se conservan: sus 507 identificadores (I140, I141, I142) están en la matriz.",
    origin_git={"fronts": {"ws/obligations (analysis)": "eb93219", "ws/obligations (multimedia)": "1cc10f2", "ws/obligations (differential)": "ccf844c"}},
    provenance={"instruction": "1.4.0; 1.4.1; 1.4.2", "agent": "obligations", "execution": "RUN-1.4.0; RUN-1.4.1; RUN-1.4.2"},
    authorities=["doc/project-management/compliance-matrix.rst"])
A["reference-inventory"] = dict(FIND,
    title="Inventario de referencias",
    objective="Conservar hallazgos, guiones de inspección de /tmp y datos de disponibilidad del inventario de referencias.",
    origin_git={"fronts": {"ws/inventory (multimedia)": "12d50d1", "ws/inventory (differential)": "2f4ea29"}, "read_only": ["references (1.4.0)"]},
    provenance={"instruction": "1.4.0; 1.4.1; 1.4.2", "agent": "references; inventory", "execution": "RUN-1.4.0; RUN-1.4.1; RUN-1.4.2"},
    authorities=[KB + "reference-inventory.rst"],
    reproduce=["`scripts/scan.sh` (solo lectura) enumeró repositorios .git de /tmp → results/scan.tsv; `scripts/avail.sh` comprobó disponibilidad → results/avail.tsv. results/hf-datasets.tsv: revisión, licencia y acceso de 26 conjuntos de Hugging Face consultados en la 1.4.2."])
A["independent-audit"] = dict(FIND,
    title="Auditorías independientes y sus correcciones",
    objective="Conservar los informes de auditoría independiente (visión y dominio, multimedia e inferencia local, técnica y semántica de la investigación diferencial), las correcciones y las propuestas de corrección de la matriz.",
    origin_git={"audited": {"ad90989": "analysis/product-vision-and-domain", "a9ff759": "research/multimedia-and-local-inference", "a250e61": "research/model-resources-and-native-integration"}, "fronts": {"ws/corrections": "5cd8d50"}},
    provenance={"instruction": "1.4.0; 1.4.1; 1.4.2", "agent": "audit; audit-sem; audit-tech; corrections", "execution": "RUN-1.4.0; RUN-1.4.1; RUN-1.4.2"},
    authorities=["doc/project-management/execution-register.rst", "doc/project-management/compliance-matrix.rst"],
    reproduce=["`scripts/matrix_rows.py` extrae las filas I141 de la matriz de un árbol de auditoría (ruta fija /tmp/w141-audit) para contarlas y comprobarlas."])
A["continuity-decisions"] = dict(FIND,
    title="Preparación de las decisiones del Responsable (plan de continuidad)",
    objective="Conservar los hallazgos operativos del frente decisions.",
    origin_git={"fronts": {"ws/decisions": "dd03102"}},
    provenance={"instruction": "1.4.2", "agent": "decisions", "execution": "RUN-1.4.2"},
    authorities=["doc/project-management/continuity-plan.rst"])
A["documentation-format-migration"] = dict(FIND,
    title="Migración de la documentación a RST y diagramas PlantUML",
    objective="Conservar los hallazgos y las salidas de verificación final de los frentes markdown y plantuml.",
    origin_git={"fronts": {"ws/markdown": "ebd01d4", "ws/markdown2": "79db88e", "ws/plantuml": "f3db241"}},
    provenance={"instruction": "1.4.0", "sections": ["125-140"], "agent": "markdown; plantuml", "execution": "RUN-1.4.0"},
    authorities=["doc/standards/rst-representation.rst", "doc/engineering/documentation-strategy.rst", "doc/knowledge-base/references/index.rst"])
A["ffmpeg-acquisition"] = dict(FIND,
    title="Obtención y verificación de ffmpeg",
    objective="Conservar los hallazgos del frente ffmpeg y el resumen de población de pruebas de su línea base.",
    origin_git={"fronts": {"ws/ffmpeg": "9a40eff"}},
    provenance={"instruction": "1.4.0", "sections": ["141-148"], "agent": "ffmpeg", "execution": "RUN-1.4.0"},
    authorities=["doc/architecture/decisions/adr-0039-ffmpeg-build-in-user-data-directory.rst", "doc/engineering/dependency-register.rst"])
A["agent-integration-coordination"] = dict(FIND,
    title="Coordinación e integración de frentes",
    objective="Conservar los contextos de asignación entregados a los frentes y los guiones y registros de integración de la coordinación.",
    origin_git={"integration_branches": ["analysis/product-vision-and-domain", "research/multimedia-and-local-inference", "research/model-resources-and-native-integration"]},
    provenance={"instruction": "1.4.0; 1.4.1; 1.4.2", "agent": "coordinación", "execution": "RUN-1.4.0; RUN-1.4.1; RUN-1.4.2"},
    authorities=["doc/project-management/execution-register.rst", "doc/project-management/agent-coordination.rst"],
    reproduce=["`scripts/merge-*.sh` fusionaban `ws/<frente>` con `--no-ff` y registraban si el frente tocó autoridades compartidas (results/merge-log.txt); results/regen-log.txt registra las regeneraciones de la vista de disposición."])

A["documentation-root-migration"] = dict(
    kind="research",
    title="Traslado de la documentación a doc/ y conversión de Markdown a RST",
    objective="Conservar los guiones propios de inventario, conversión por lotes y controles de anulación, el esquema de etiquetas, el encargo común y los informes de auditoría de la reorganización documental.",
    origin_git={"integration_branch": "docs/documentation-reorganization", "inventory_base": "9f2b0e9", "internal_links_commit": "355e60d", "audited": {"0e2f2e1": "QA130", "ac02892": "REQA130", "5ec0b9e": "lote F"}},
    provenance={"instruction": "1.3.0", "sections": ["27", "57-60", "73-89", "128-131"], "agent": "inventory; conversión; audit-abc; audit-f; QA130; REQA130", "execution": "RUN-1.3.0"},
    published=[EXP + "path-dependencies.json", EXP + "internal-links.json", EXP + "rst-label-map.csv", EXP + "documentation-baseline.json", EXP + "documentation-move-checks.json"],
    authorities=["doc/engineering/documentation-strategy.rst", "doc/engineering/document-disposition.rst", "doc/standards/rst-representation.rst"],
    references=[],
    dependencies=["Árbol del repositorio en el commit indicado (los guiones importan tools/ desde el directorio de trabajo)", "Python del entorno del proyecto"],
    conditions="Árboles de trabajo desprendidos en los commits indicados.",
    reproduce=[
        "`python3 -I scripts/path_dependencies.py <salida>.json` desde un árbol en 9f2b0e9 regenera path-dependencies.json igual salvo el campo date (comprobado en esta recuperación).",
        "`python scripts/anchor_labels.py --root docs/source --json <j> --csv <c>` desde un árbol en 355e60d con el entorno del proyecto regenera rst-label-map.csv byte a byte y el summary y collisions de internal-links.json (comprobado).",
        "documentation_baseline.py ejecuta los gates y una construcción: no se reprodujo.",
    ],
    limitations=["Los guiones contienen rutas de /tmp/ev130 y /tmp/ehangor.", "Los resultados brutos de comparación por lotes y el inventario completo de enlaces (1,1 MB) quedan diferidos con su SHA-256 en el inventario de recuperación."],
)
