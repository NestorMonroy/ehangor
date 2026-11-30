"""Assemble the Qwen3-ASR CPU evidence JSON from the raw run (research only).

Usage: python3 -I finalize_qwen3_asr.py <raw.json> <out.json>
Keeps per-repetition metrics; keeps the transcript of the first repetition per run and the
text SHA-256 of every repetition (identical texts are visible by hash).
"""
import hashlib
import json
import statistics
import sys
from pathlib import Path

raw = json.loads(Path(sys.argv[1]).read_text())


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


S = "/tmp/exp142/experiments/scripts/"
runs = []
for e in raw["runs"]:
    reps = []
    for r in e["repetitions"]:
        reps.append({k: r[k] for k in (
            "repetition", "exit_code", "load_s", "serve_s", "wall_s", "user_s", "sys_s", "max_rss_kib", "foreign_cpu_s",
            "quiet_wait_s", "pre_busy_fraction", "loadavg_before", "loadavg_after", "rtf_cpu", "rtf_wall", "rtf_serve",
            "rtf_engine", "prompt_ms_total", "predicted_ms_total", "text_sha256", "error_rates")}
                    | {"errors": len(r["errors"]),
                       "tokens_evaluated_total": sum(x or 0 for x in r["tokens_evaluated"]),
                       "tokens_predicted_total": sum(x or 0 for x in r["tokens_predicted"]),
                       "truncated_outputs": sum(1 for x in r["truncated"] if x),
                       "stop_types": {t: r["stop_type"].count(t) for t in set(r["stop_type"])}})
    first = e["repetitions"][0]
    rates0 = first["error_rates"]
    cpu = [x["user_s"] + x["sys_s"] for x in reps]
    clean = [x for x in reps if x["foreign_cpu_s"] <= max(0.5, 0.10 * (x["user_s"] + x["sys_s"]))]
    entry = {
        "id": e["id"], "corpus": e["corpus"], "segmentation": e["segmentation"], "inputs": e["inputs"],
        "repetitions_ok": sum(1 for x in reps if x["exit_code"] == 0 and x["errors"] == 0),
        "identical_text_across_repetitions": len({x["text_sha256"] for x in reps}) == 1,
        "error_rates": rates0,
        "max_rss_mib_median": round(statistics.median(x["max_rss_kib"] for x in reps) / 1024, 1),
        "rtf_cpu_median": round(statistics.median(x["rtf_cpu"] for x in reps), 4),
        "rtf_engine_median": round(statistics.median(x["rtf_engine"] for x in reps), 4),
        "rtf_serve_clean_median": round(statistics.median(x["rtf_serve"] for x in clean), 4) if clean else None,
        "load_s_median": round(statistics.median(x["load_s"] for x in reps), 3),
        "cpu_s_median": round(statistics.median(cpu), 1),
        "clean_repetitions": len(clean),
        "tokens_evaluated_first_rep": first["tokens_evaluated"] if len(first["tokens_evaluated"]) <= 3 else
        {"total": sum(first["tokens_evaluated"]), "max": max(first["tokens_evaluated"]), "per_input": first["tokens_evaluated"]},
        "tokens_predicted_first_rep": first["tokens_predicted"] if len(first["tokens_predicted"]) <= 3 else
        {"total": sum(first["tokens_predicted"]), "max": max(first["tokens_predicted"])},
        "segment_bounds": e["segment_bounds"] if e["segmentation"] == "vad" else None,
        "transcript_first_rep": first["transcript"],
        "repetitions": reps,
    }
    if "vad" in e:
        entry["vad"] = e["vad"]
    runs.append(entry)

first_log = raw["runs"][0]["repetitions"][0]["server_log_lines_of_interest"]
doc = {
    "experiment": {
        "id": "qwen3-asr-cpu-transcription",
        "nature": "isolated research experiment (ehangor 1.4.2, sections 39, 102-104 and 188); not product code, not a product dependency",
        "question": "Does Qwen3-ASR 0.6B (the GGUF and audio projector that Off Grid AI uses) transcribe the corpora of the 1.4.2 ASR campaign on llama.cpp CPU under the limits fixed by Off Grid AI (context 4096, 1024 output tokens), with what error, memory and CPU cost, and what happens above the about 236 s bound with and without the campaign VAD?",
        "emulated_call": "Off Grid AI src/services/qwenAsrEngine.ts at 25ed01f844eb7dbf1ff8cb2a267862e40e2b7b90, lines 15-16 (n_ctx 4096, n_predict 1024), 45-54 (Android: CPU, no GPU layers), 65-86 (one user turn holding only the audio; pinned language prefill 'language <Name><asr_text>'; temperature 0), 28-32 (parseQwenAsrText). llama-server replaces llama.rn: same llama.cpp model code, different binding (llama.rn not executed).",
        "verdict_rule": "No acceptance criteria are approved (D141-07 pending): a combination that ran 3/3 with output is EXECUTABLE_NOT_QUALIFIED; output that is unusable without any error is an observed failure mode of that configuration, not INCOMPATIBLE.",
        "date_utc": raw["date_utc"],
    },
    "environment": {
        "platform": raw["platform"], "cpu_count": raw["cpu_count"],
        "cpu": "Intel(R) Xeon(R) Processor @ 2.10GHz, 2 vCPU (same VM as asr-cpu-comparison.json)",
        "memory_total_mib": 8023, "swap": "none", "os": "Ubuntu 24.04.5 LTS, kernel 6.18.44",
        "shared_vm": "other agents of the run used the same VM; loadavg before and after each repetition and foreign_cpu_s are recorded",
        "omp_wait_policy": "PASSIVE",
    },
    "provenance": {
        "runtime": {
            "name": "llama.cpp", "repository": "https://github.com/ggml-org/llama.cpp",
            "commit": "918fe468dbaae80bcdaf975c1b368023f2578ead", "tree": "bdbdb2597716650d5f3742a4316d54ec8473abf7",
            "commit_date": "2026-11-28T23:03:31+01:00", "license": "MIT",
            "acquisition": "git fetch --depth 1 of the commit into /tmp/exp142/experiments/src/llama.cpp (the /tmp/ref141 checkout of the same commit is sparse, without src/)",
            "build": "cmake -DCMAKE_BUILD_TYPE=Release -DGGML_NATIVE=ON -DBUILD_SHARED_LIBS=OFF -DLLAMA_CURL=OFF -DLLAMA_OPENSSL=OFF -DLLAMA_BUILD_TESTS=OFF -DLLAMA_BUILD_EXAMPLES=OFF; targets llama-server and llama-mtmd-cli; GCC 13.3.0, CMake 3.28.3",
            "version_string": "1.1.0-dev (build 1, commit 918fe46)",
            "binaries_sha256": {"llama-server": sha("/tmp/exp142/experiments/src/llama.cpp/build/bin/llama-server"),
                                "llama-mtmd-cli": sha("/tmp/exp142/experiments/src/llama.cpp/build/bin/llama-mtmd-cli")},
            "qwen3a_support": "tools/mtmd/mtmd-audio.cpp lines 581-606 (mtmd_audio_preprocessor_qwen3a), tools/mtmd/mtmd-graph.cpp line 960",
            "server_command": "llama-server -m <Q8_0> --mmproj <mmproj Q8_0> -c 4096 -np 1 -t 2 -ngl 0 --no-mmproj-offload --host 127.0.0.1 --port 18142 --no-webui (env LLAMA_MEDIA_MARKER=<__media__>, OMP_WAIT_POLICY=PASSIVE)",
            "requests": "POST /apply-template {messages:[{role:user, content:[{type:input_audio, input_audio:{data:<base64 wav>, format:wav}}]}]}; then POST /completion {prompt:{prompt_string:<template>+'language <English|Spanish><asr_text>', multimodal_data:[<base64 wav>]}, n_predict:1024, temperature:0, cache_prompt:false, seed:0}",
            "server_log_lines_first_repetition": first_log,
        },
        "model": {
            "repository": "https://huggingface.co/ggml-org/Qwen3-ASR-0.6B-GGUF",
            "revision": "b98bf4381df3b400b929dcaff0dc83b6dafe221b", "revision_date": "2026-11-21T11:49:58Z",
            "license": "apache-2.0 (card and tags)", "base_model": "Qwen/Qwen3-ASR-0.6B at 5eb144179a02acc5e5ba31e748d22b0cf3e303b0 (license:apache-2.0; equals .src_sha PRIMARY)",
            "card_requirement": "a llama.cpp build that includes ggml-org/llama.cpp pull request 32571 (not verified by number: the depth-1 clone has no history; qwen3a support is present in the source)",
            "files": [
                {"name": "Qwen3-ASR-0.6B-Q8_0.gguf", "size_bytes": 804749536, "sha256": "05c9e10cecb37f6fc0cac0e786195dba82f12c15021f0b8a09473dbf3b6f090d"},
                {"name": "mmproj-Qwen3-ASR-0.6B-Q8_0.gguf", "size_bytes": 214392544, "sha256": "3b5e371a03e7d14bc1b5a66f38ff3c5eec3a99b3f96deb72b3814da9adafb16d"}],
            "source": "https://huggingface.co/ggml-org/Qwen3-ASR-0.6B-GGUF/resolve/b98bf4381df3b400b929dcaff0dc83b6dafe221b/<file> (normal TLS verification); sha256 equals the LFS oid",
            "deleted_after_run": True,
        },
        "scripts": {n: {"path": S + n, "sha256": sha(S + n)} for n in ("run_qwen3_asr.py", "vad_segment.py", "finalize_qwen3_asr.py")}
        | {"qwen3-asr-config.json": {"path": "/tmp/exp142/experiments/qwen3-asr-config.json", "sha256": sha("/tmp/exp142/experiments/qwen3-asr-config.json")},
           "campaign_driver_functions": {"path": "/tmp/exp142/speech/scripts/run_asr_campaign.py", "sha256": sha("/tmp/exp142/speech/scripts/run_asr_campaign.py"),
                                         "use": "normalize, edit_ops and cer are loaded from this file (ast) so the metrics use the campaign implementation"}},
        "vad": {"engine": "sherpa-onnx 2.0.3 Silero VAD (campaign venv)", "model_sha256": "a35ebf52fd3ce5f1469b2a36158dba761bc47b973ea3382b3186ca15b1f5af28",
                "settings": "threshold 0.5, min silence 0.25 s, min speech 0.25 s, max speech 15 s (asr_worker.py of the campaign)",
                "check": "109 segments with bounds identical to sherpa-parakeet-v3-vad-es-long of asr-cpu-comparison.json",
                "note": "segmentation runs before the measured server process; its cost is reported in the vad field of the run"},
    },
    "corpora": raw["corpora"],
    "method": {
        "repetitions": 3, "process_per_repetition": "fresh llama-server process; peak RSS and CPU from os.wait4 after SIGTERM",
        "normalization_and_rates": "same as asr-cpu-comparison.json (functions loaded from the campaign driver)",
        "rtf": "rtf_cpu = (user+sys of the server process, load included) / audio duration; rtf_engine = sum of prompt_ms + predicted_ms reported by the server / duration; rtf_serve = wall time from health OK to last response / duration (only clean repetitions in rtf_serve_clean_median); load_s = wall time until /health answers 200",
        "clean_repetition": "foreign_cpu_s <= max(0.5 s, 10 % of the server CPU), as in the campaign",
    },
    "runs": runs,
}
Path(sys.argv[2]).write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n")
