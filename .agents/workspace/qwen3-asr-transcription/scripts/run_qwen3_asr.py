"""Qwen3-ASR on llama.cpp CPU, emulating the Off Grid AI call (research only, not product code).

Usage: python3 -I run_qwen3_asr.py <config.json> <raw_out.json> [run_id,...]

Each repetition is a fresh llama-server process (n_ctx 4096, one slot, CPU only, 2 threads).
For every audio input the driver asks the server to format one user turn holding only the audio
(/apply-template), appends the OGAM prefill `language <Name><asr_text>` (qwenAsrEngine.ts:76-82),
and calls /completion with temperature 0 and n_predict 1024 (qwenAsrEngine.ts:15-16, 72).
Peak RSS and CPU time of the server come from os.wait4 after SIGTERM. The text normalization,
WER and CER functions are loaded from the campaign driver itself (same implementation).
"""
import ast
import base64
import datetime
import hashlib
import json
import os
import platform
import re
import signal
import subprocess
import sys
import tempfile
import time
import unicodedata
import urllib.error
import urllib.request
from pathlib import Path

cfg = json.loads(Path(sys.argv[1]).read_text())
out_path = Path(sys.argv[2])
RUN_ONLY = set(sys.argv[3].split(",")) if len(sys.argv) > 3 else None
REPS = cfg["repetitions"]

# Load normalize, edit_ops and cer from the campaign driver without executing its top-level code.
_src = Path(cfg["campaign_driver"]).read_text()
_ns = {"re": re, "unicodedata": unicodedata}
_mod = ast.parse(_src)
_mod.body = [n for n in _mod.body if isinstance(n, ast.FunctionDef) and n.name in ("normalize", "edit_ops", "cer")]
exec(compile(_mod, cfg["campaign_driver"], "exec"), _ns)
normalize, edit_ops, cer = _ns["normalize"], _ns["edit_ops"], _ns["cer"]

OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))  # localhost: never through a proxy
PORT = cfg.get("port", 18142)
BASE = f"http://127.0.0.1:{PORT}"


def http(path, body=None, timeout=3600):
    data = None if body is None else json.dumps(body).encode()
    req = urllib.request.Request(BASE + path, data=data, headers={"Content-Type": "application/json"})
    try:
        with OPENER.open(req, timeout=timeout) as r:
            return r.status, json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        raw = e.read()
        try:
            return e.code, json.loads(raw)
        except ValueError:
            return e.code, {"raw": raw.decode(errors="replace")}


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def cpu_busy_s():
    v = list(map(int, open("/proc/stat").readline().split()[1:]))
    return (v[0] + v[1] + v[2] + v[5] + v[6] + v[7]) / os.sysconf("SC_CLK_TCK")


def busy_fraction(seconds=3):
    b0, t0 = cpu_busy_s(), time.monotonic()
    time.sleep(seconds)
    return round((cpu_busy_s() - b0) / ((time.monotonic() - t0) * os.cpu_count()), 3)


def wait_quiet(max_wait_s, threshold=0.30):
    waited = 0.0
    while True:
        frac = busy_fraction()
        if frac < threshold or waited >= max_wait_s:
            return round(waited, 1), frac
        time.sleep(20)
        waited += 23


def parse_qwen(raw):
    # Same steps as parseQwenAsrText (qwenAsrEngine.ts:28-32); the prefill already holds <asr_text>.
    at = raw.rfind("<asr_text>")
    body = raw[at + len("<asr_text>"):] if at >= 0 else re.sub(r"^\s*language\s+\S+\s*", "", raw, flags=re.I)
    return re.sub(r"</?asr_text>", "", re.sub(r"<\|[^|>]*\|>", "", body)).strip()


def transcribe(wav, language_name):
    b64 = base64.b64encode(Path(wav).read_bytes()).decode()
    msg = [{"role": "user", "content": [{"type": "input_audio", "input_audio": {"data": b64, "format": "wav"}}]}]
    st, tpl = http("/apply-template", {"messages": msg})
    if st != 200:
        return {"error": {"stage": "apply-template", "status": st, "body": tpl}}
    prompt = tpl["prompt"] + f"language {language_name}<asr_text>"
    if prompt.count(cfg["media_marker"]) != 1:
        return {"error": {"stage": "media-marker", "prompt_head": prompt[:300]}}
    t0 = time.monotonic()
    st, res = http("/completion", {"prompt": {"prompt_string": prompt, "multimodal_data": [b64]},
                                   "n_predict": cfg["n_predict"], "temperature": 0, "cache_prompt": False,
                                   "seed": 0})
    wall = time.monotonic() - t0
    if st != 200:
        return {"error": {"stage": "completion", "status": st, "body": res}, "request_wall_s": round(wall, 3)}
    keep = {k: res.get(k) for k in ("tokens_predicted", "tokens_evaluated", "truncated", "stop_type",
                                     "stopping_word", "timings")}
    return {"raw": res.get("content", ""), "text": parse_qwen(res.get("content", "")),
            "request_wall_s": round(wall, 3), **keep}


def run_once(inputs, language_name):
    waited, pre_frac = wait_quiet(cfg.get("max_quiet_wait_s", 0))
    load_before = open("/proc/loadavg").read().split()[:3]
    cmd = [cfg["server"], "-m", cfg["model"], "--mmproj", cfg["mmproj"], "-c", str(cfg["n_ctx"]), "-np", "1",
           "-t", str(cfg["threads"]), "-ngl", "0", "--no-mmproj-offload", "--host", "127.0.0.1", "--port", str(PORT),
           "--no-webui"]
    busy0 = cpu_busy_s()
    t0 = time.monotonic()
    with tempfile.TemporaryFile("w+") as fe:
        proc = subprocess.Popen(cmd, stdout=fe, stderr=subprocess.STDOUT, text=True,
                                # LLAMA_MEDIA_MARKER pins the marker (server-common.cpp:197-206) so the
                                # driver can check that the formatted prompt holds exactly one audio slot.
                                env={**os.environ, "OMP_WAIT_POLICY": "PASSIVE",
                                     "LLAMA_MEDIA_MARKER": cfg["media_marker"]})
        load_s = None
        while proc.poll() is None and time.monotonic() - t0 < 600:
            try:
                st, _ = http("/health", timeout=5)
                if st == 200:
                    load_s = time.monotonic() - t0
                    break
            except (urllib.error.URLError, ConnectionError, OSError):
                pass
            time.sleep(0.05)
        outputs = []
        if load_s is not None:
            for wav in inputs:
                outputs.append(transcribe(wav, language_name))
        process_end = time.monotonic()
        if proc.poll() is None:
            proc.send_signal(signal.SIGTERM)
        _, status, ru = os.wait4(proc.pid, 0)
        wall = time.monotonic() - t0
        busy = cpu_busy_s() - busy0
        fe.seek(0)
        log = fe.read()
    return {"exit_code": os.waitstatus_to_exitcode(status), "wall_s": round(wall, 3),
            "serve_s": None if load_s is None else round(process_end - t0 - load_s, 3),
            "load_s": None if load_s is None else round(load_s, 3),
            "max_rss_kib": ru.ru_maxrss, "user_s": round(ru.ru_utime, 3), "sys_s": round(ru.ru_stime, 3),
            "foreign_cpu_s": round(busy - ru.ru_utime - ru.ru_stime, 3), "quiet_wait_s": waited,
            "pre_busy_fraction": pre_frac, "loadavg_before": load_before,
            "loadavg_after": open("/proc/loadavg").read().split()[:3], "outputs": outputs,
            "server_log_tail": log[-6000:], "server_log_sha256": hashlib.sha256(log.encode()).hexdigest(),
            "server_log_lines_of_interest": [l for l in log.splitlines()
                                             if re.search(r"n_ctx|exceed|error|audio|mtmd|qwen3|CPU_REPACK|system_info|load time|model size", l, re.I)][:80]}


corpora = {cid: {**c, "sha256": sha256(c["audio"])} for cid, c in cfg["corpora"].items()}
results = []
for run in cfg["runs"]:
    if RUN_ONLY and run["id"] not in RUN_ONLY:
        continue
    corpus = corpora[run["corpus"]]
    dur = corpus["duration_s"]
    if run.get("segments"):
        seg_doc = json.loads(Path(run["segments"]).read_text())
        assert seg_doc["audio_sha256"] == corpus["sha256"]
        inputs = [str(Path(run["segments"]).parent / s["file"]) for s in seg_doc["segments"]]
        bounds = [[s["start"], s["end"]] for s in seg_doc["segments"]]
    else:
        inputs, bounds, seg_doc = [corpus["audio"]], [[0.0, dur]], None
    entry = {"id": run["id"], "corpus": run["corpus"], "segmentation": "vad" if seg_doc else "whole-file",
             "inputs": len(inputs), "segment_bounds": bounds, "repetitions": []}
    if seg_doc:
        entry["vad"] = {k: seg_doc[k] for k in ("settings", "vad_wall_s", "vad_cpu_s", "speech_s", "vad_model_sha256")}
    for rep in range(1, REPS + 1):
        r = run_once(inputs, run["language_name"])
        errors = [o["error"] for o in r["outputs"] if "error" in o]
        text = "\n".join(o.get("text", "") for o in r["outputs"])
        rates = {}
        for rule in corpus["normalizations"]:
            ref, hyp = normalize(corpus["reference"], rule), normalize(text, rule)
            rates[rule] = {**edit_ops(ref, hyp), "cer": cer(ref, hyp)}
        cpu = r["user_s"] + r["sys_s"]
        timings = [o.get("timings") or {} for o in r["outputs"]]
        prompt_ms = sum(t.get("prompt_ms", 0) for t in timings)
        pred_ms = sum(t.get("predicted_ms", 0) for t in timings)
        rep_doc = {"repetition": rep, **{k: v for k, v in r.items() if k != "outputs"},
                   "rtf_cpu": round(cpu / dur, 4), "rtf_wall": round(r["wall_s"] / dur, 4),
                   "rtf_serve": None if r["serve_s"] is None else round(r["serve_s"] / dur, 4),
                   "prompt_ms_total": round(prompt_ms, 1), "predicted_ms_total": round(pred_ms, 1),
                   "rtf_engine": round((prompt_ms + pred_ms) / 1000 / dur, 4),
                   "tokens_evaluated": [o.get("tokens_evaluated") for o in r["outputs"]],
                   "tokens_predicted": [o.get("tokens_predicted") for o in r["outputs"]],
                   "truncated": [o.get("truncated") for o in r["outputs"]],
                   "stop_type": [o.get("stop_type") for o in r["outputs"]],
                   "errors": errors, "text_sha256": hashlib.sha256(text.strip().encode()).hexdigest(),
                   "error_rates": rates, "transcript": text.strip(),
                   "raw_first_output": (r["outputs"][0].get("raw", "")[:400] if r["outputs"] else None)}
        entry["repetitions"].append(rep_doc)
        print(run["id"], rep, "exit", r["exit_code"], "load", r["load_s"], "wall", r["wall_s"], "cpu", round(cpu, 1),
              "rss_mib", round(r["max_rss_kib"] / 1024, 1), "foreign", r["foreign_cpu_s"], "errors", len(errors),
              {k: v["wer"] for k, v in rates.items()}, "loadavg", r["loadavg_before"], flush=True)
        out_path.write_text(json.dumps({"partial": True, "runs": results + [entry]}, ensure_ascii=False, indent=1))
    results.append(entry)

doc = {"date_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
       "platform": platform.platform(), "cpu_count": os.cpu_count(), "config": {k: v for k, v in cfg.items() if k != "corpora"},
       "corpora": {k: {kk: vv for kk, vv in v.items() if kk != "reference"} for k, v in corpora.items()},
       "runs": results}
out_path.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n")
