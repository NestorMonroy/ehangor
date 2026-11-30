"""Add provenance, a normalization-sensitivity analysis and summary statistics to the experiment JSON."""
import hashlib, json, re, statistics, subprocess, sys
from pathlib import Path

src, dst = Path(sys.argv[1]), Path(sys.argv[2])
scripts = [Path(p) for p in sys.argv[3:]]
d = json.loads(src.read_text())
manifest = json.loads(Path("/tmp/ref141/edge-llm-bench/evaldata/asr/librispeech-dev-clean-1272-82s/manifest.json").read_text())
ref = manifest["stream"]["reference"]

def norm(t):
    t = t.lower().replace("-", " ")
    return re.sub(r"[^a-z0-9' ]", " ", t).split()

# Illustrative extended normalization (NOT the manifest rule): only the forms observed in this run.
EXT = {"mr": ["mister"], "20s": ["twenties"], "10": ["ten"], "michelangelo": ["michael", "angelo"]}
def norm_ext(t):
    out = []
    for w in norm(t.replace("Mr.", "Mr")):
        out.extend(EXT.get(w, [w]))
    return out

def wer(r, h):
    prev = list(range(len(h) + 1))
    for i in range(1, len(r) + 1):
        cur = [i] + [0] * len(h)
        for j in range(1, len(h) + 1):
            cur[j] = min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (r[i - 1] != h[j - 1]))
        prev = cur
    return round(prev[-1] / len(r), 4)

for m in d["models"]:
    reps = m["repetitions"]
    def med(f):
        return statistics.median(f(r) for r in reps)
    def rng(f):
        v = [f(r) for r in reps]; return [min(v), max(v)]
    m["summary"] = {
        "repetitions": len(reps),
        "all_exit_codes_zero": all(r["exit_code"] == 0 for r in reps),
        "identical_transcripts": len({r["text_sha256"] for r in reps}) == 1,
        "load_time_ms_median": med(lambda r: r["timings"]["load_time_ms"]),
        "load_time_ms_range": rng(lambda r: r["timings"]["load_time_ms"]),
        "rtf_processing_median": med(lambda r: r["rtf_processing"]),
        "rtf_processing_range": rng(lambda r: r["rtf_processing"]),
        "rtf_wall_median": med(lambda r: r["rtf_wall"]),
        "max_rss_mib_median": round(med(lambda r: r["max_rss_kib"]) / 1024, 1),
        "wer_manifest_normalization": reps[0]["error_rates"]["wer"],
        "cer_manifest_normalization": reps[0]["error_rates"]["cer"],
        "wer_extended_normalization_illustrative": wer(norm_ext(ref), norm_ext(reps[0]["transcript"])),
        "cancellation_exit_latency_s_range": [min(c["exit_latency_s"] for c in m["cancellation"]),
                                               max(c["exit_latency_s"] for c in m["cancellation"])],
    }

def git(*a):
    return subprocess.run(["git", "-C", "/tmp/ref141/qual-exp/whisper-src", *a], capture_output=True, text=True).stdout.strip()

d["experiment"] = {
    "id": "whisper-cpp-cpu-transcription",
    "nature": "isolated research experiment (ehangor 1.4.1, section 104); not product code, not a product dependency",
    "question": "Can a pinned whisper.cpp build transcribe a short permitted-use English stream on a Linux CPU, and what load time, processing RTF, peak RSS, error rate and cancellation behaviour does it show under a fixed configuration?",
    "verdict_candidate": "EXECUTABLE_NOT_QUALIFIED",
    "verdict_reason": "Inference demonstrated (3/3 repetitions per model, exit 0, identical transcripts) but no acceptance criteria exist for any ehangor activity, the corpus is 82 s of one read-speech speaker, timestamps were not compared with a reference alignment, recovery was not evaluated and the environment is one 2-vCPU virtual machine.",
}
d["provenance"] = {
    "runtime": {"name": "whisper.cpp", "url": "https://github.com/ggml-org/whisper.cpp", "commit": git("rev-parse", "HEAD"),
                "commit_date": git("log", "-1", "--format=%cI"), "license": "MIT (LICENSE at the commit)",
                "build": "cmake -S whisper-src -B whisper-build -DCMAKE_BUILD_TYPE=Release -DWHISPER_BUILD_TESTS=OFF -DBUILD_SHARED_LIBS=OFF -DGGML_NATIVE=ON; cmake --build whisper-build -j2 --target whisper-cli",
                "compiler": subprocess.run(["gcc", "--version"], capture_output=True, text=True).stdout.splitlines()[0],
                "cmake": subprocess.run(["cmake", "--version"], capture_output=True, text=True).stdout.splitlines()[0],
                "binary_sha256": hashlib.sha256(Path("/tmp/ref141/qual-exp/whisper-build/bin/whisper-cli").read_bytes()).hexdigest(),
                "note": "Built from a separate full shallow clone at the same commit as /tmp/ref141/whisper.cpp, whose sparse checkout lacks src/ and ggml/."},
    "models": [{"file": m["file"], "source": f"https://huggingface.co/ggerganov/whisper.cpp/resolve/5359861c739e955e79d9a303bcbc70fb988958b1/{m['file']}",
                "repository_revision": "5359861c739e955e79d9a303bcbc70fb988958b1", "size_bytes": m["size_bytes"], "sha256": m["sha256"],
                "sha256_matches_hf_lfs_oid": True, "license": "MIT (repository card); OpenAI Whisper weights released under MIT",
                "format": "ggml (whisper.cpp), F16 weights as distributed"} for m in d["models"]],
    "audio": {"source": "LibriSpeech dev-clean (Panayotov, Chen, Povey, Khudanpur 2015), speaker 1272, ten utterances",
              "license": "CC BY 4.0", "obtained_from": "edge-llm-bench evaldata/asr/librispeech-dev-clean-1272-82s at 76711d45aee03541835a02cb1624cbbb3d112c31",
              "parts": [{"file": u["file"], "sha256": u["sha256"], "duration_s": u["duration_s"]} for u in manifest["utterances"]],
              "stream_rule": manifest["stream"]["rule"], "stream_frames": manifest["stream"]["frames"]},
    "memory_measurement": "os.wait4 ru_maxrss of the whisper-cli child (equivalent to GNU time 'Maximum resident set size'); /usr/bin/time is not installed on the host",
    "rtf_definition": "rtf_processing = (whisper total_time - load_time) / audio duration; rtf_wall = process wall time / audio duration",
    "command": "whisper-cli -m <model> -f <stream.wav> -l en -t 2 -otxt -oj -of <tmp>/out (defaults: beam size 5, best-of 5, flash attention on)",
    "cancellation_command": "whisper-cli -m <model> -f <stream.wav> -l en -t 2 -np; SIGINT 3 s after start",
    "scripts": {p.name: {"sha256": hashlib.sha256(p.read_bytes()).hexdigest(), "source": p.read_text()} for p in scripts},
    "not_versioned": "model weights, audio files and binaries stay outside Git (/tmp/ref141/qual-exp)",
}
d["limitations"] = [
    "One virtual machine: 2 vCPU Intel Xeon @ 2.10GHz with AVX-512/AMX; no GPU, no mobile hardware; no thermal or energy measurement possible.",
    "Corpus: 82.335 s of read speech, one speaker, English; not lectures, not technical vocabulary, no noise, no long-form content.",
    "WER depends on normalization: the manifest rule does not expand numbers or abbreviations; the extended value only maps forms observed here and is illustrative.",
    "Timestamps: segment offsets were checked for monotonicity and end time only; no reference alignment exists in the manifest.",
    "Cancellation is process termination by SIGINT (default action, exit -2), not cooperative cancellation; recovery and resumption were not evaluated (whisper-cli has no resume).",
    "Page cache was warm after the first run; load time reflects a cached model file.",
]
d["applicability"] = {
    "affected_authorities": ["UC-33", "C16", "NEED-05", "NEED-07", "SUP-P10 (proposed)", "R-38", "R-39", "R-42"],
    "disposition": "EXTENDS_EXISTING",
    "note": "Evidence for the qualification procedure only; it does not select whisper.cpp, a model or a configuration for ehangor.",
}
dst.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n")
for m in d["models"]:
    print(m["file"], json.dumps(m["summary"]))
