"""Comparative CPU ASR campaign (research only, not product code).

Usage: python3 -I run_asr_campaign.py <campaign.json> <raw_out.json>
campaign.json lists corpora (audio, reference, language, normalization) and runs
(id, kind whisper-cli|worker, model, corpus, ...). Every repetition is a fresh process;
peak RSS comes from os.wait4 (ru_maxrss of the child). Metrics are computed here with one
implementation for every engine, so the 1.4.1 whisper figures can be re-derived as a control.
"""
import datetime
import hashlib
import json
import os
import platform
import re
import subprocess
import sys
import tempfile
import time
import unicodedata
from pathlib import Path

cfg = json.loads(Path(sys.argv[1]).read_text())
out_path = Path(sys.argv[2])
REPS = cfg.get("repetitions", 3)
RUN_ONLY = set(sys.argv[3].split(",")) if len(sys.argv) > 3 else None
THREADS = cfg.get("threads", 2)


def normalize(text, rule):
    if rule == "en-ascii":
        # Same rule as the 1.4.1 manifest: lowercase; hyphen -> space; keep a-z 0-9 apostrophe space.
        text = text.lower().replace("-", " ")
        return re.sub(r"[^a-z0-9' ]", " ", text).split()
    if rule in ("es-unicode", "es-folded"):
        # Lowercase; hyphen -> space; keep Unicode letters, digits and apostrophe; collapse.
        text = unicodedata.normalize("NFC", text.lower()).replace("-", " ")
        if rule == "es-folded":
            text = "".join(c for c in unicodedata.normalize("NFD", text) if unicodedata.category(c) != "Mn")
        return re.sub(r"[^\w' ]|_", " ", text).split()
    raise ValueError(rule)


def edit_ops(ref, hyp):
    n, m = len(ref), len(hyp)
    d = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        d[i][0] = i
    for j in range(m + 1):
        d[0][j] = j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            d[i][j] = min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (ref[i - 1] != hyp[j - 1]))
    i, j, s, dl, ins = n, m, 0, 0, 0
    while i > 0 or j > 0:
        if i > 0 and j > 0 and d[i][j] == d[i - 1][j - 1] + (ref[i - 1] != hyp[j - 1]):
            s += ref[i - 1] != hyp[j - 1]
            i -= 1
            j -= 1
        elif i > 0 and d[i][j] == d[i - 1][j] + 1:
            dl += 1
            i -= 1
        else:
            ins += 1
            j -= 1
    return {"substitutions": s, "deletions": dl, "insertions": ins, "reference_words": n,
            "wer": round((s + dl + ins) / n, 4)}


def cer(ref_words, hyp_words):
    r, h = " ".join(ref_words), " ".join(hyp_words)
    prev = list(range(len(h) + 1))
    for i in range(1, len(r) + 1):
        cur = [i] + [0] * len(h)
        for j in range(1, len(h) + 1):
            cur[j] = min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (r[i - 1] != h[j - 1]))
        prev = cur
    return round(prev[-1] / len(r), 4)


def cpu_busy_s():
    # System-wide busy CPU seconds from /proc/stat (user+nice+system+irq+softirq+steal).
    f = open("/proc/stat").readline().split()[1:]
    v = list(map(int, f))
    return (v[0] + v[1] + v[2] + v[5] + v[6] + v[7]) / os.sysconf("SC_CLK_TCK")


def wait_quiet(max_wait_s=0, threshold=0.30):
    # Wait until the machine is quiet (other agents share it): busy fraction over 3 s below threshold, at most max_wait_s.
    waited = 0.0
    while True:
        b0, t0 = cpu_busy_s(), time.monotonic()
        time.sleep(3)
        frac = (cpu_busy_s() - b0) / ((time.monotonic() - t0) * os.cpu_count())
        if frac < threshold or waited >= max_wait_s:
            return round(waited, 1), round(frac, 3)
        time.sleep(20)
        waited += 23


def run_measured(cmd, attempts=1):
    # Repeat a repetition contaminated by other processes: foreign CPU above 10 % of the child's CPU
    # (minimum 0.5 s). Discarded attempts are kept as counts so the contamination stays visible.
    discarded = []
    for _ in range(attempts):
        r = run_once(cmd)
        child = r["user_s"] + r["sys_s"]
        if r["foreign_cpu_s"] <= max(0.5, 0.10 * child):
            break
        discarded.append({"wall_s": r["wall_s"], "foreign_cpu_s": r["foreign_cpu_s"]})
    r["discarded_contaminated_attempts"] = discarded
    return r


def run_once(cmd):
    waited, idle_frac = wait_quiet()
    busy0 = cpu_busy_s()
    t0 = time.monotonic()
    with tempfile.TemporaryFile("w+") as fo, tempfile.TemporaryFile("w+") as fe:
        # OMP_WAIT_POLICY=PASSIVE: OpenMP threads of whisper.cpp sleep instead of spinning at barriers,
        # so contention from other processes on the shared VM does not inflate CPU time; results unchanged.
        proc = subprocess.Popen(cmd, stdout=fo, stderr=fe, text=True, env={**os.environ, "OMP_WAIT_POLICY": "PASSIVE"})
        _, status, ru = os.wait4(proc.pid, 0)
        wall = time.monotonic() - t0
        busy = cpu_busy_s() - busy0
        foreign = busy - ru.ru_utime - ru.ru_stime
        fo.seek(0)
        fe.seek(0)
        return {"exit_code": os.waitstatus_to_exitcode(status), "wall_s": round(wall, 3),
                "max_rss_kib": ru.ru_maxrss, "user_s": round(ru.ru_utime, 3), "sys_s": round(ru.ru_stime, 3),
                "stdout": fo.read(), "stderr": fe.read(),
                "quiet_wait_s": waited, "pre_busy_fraction": idle_frac,
                "foreign_cpu_s": round(foreign, 3), "loadavg_after": open("/proc/loadavg").read().split()[:3]}


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def whisper_timings(stderr):
    t = {}
    for key in ("load time", "mel time", "sample time", "encode time", "decode time", "batchd time",
                "prompt time", "total time"):
        m = re.search(rf"whisper_print_timings:\s+{key}\s*=\s*([0-9.]+) ms", stderr)
        if m:
            t[key.replace(" ", "_") + "_ms"] = float(m.group(1))
    return t


corpora = {}
for cid, c in cfg["corpora"].items():
    corpora[cid] = {**c, "sha256": sha256(c["audio"])}

results = []
for run in cfg["runs"]:
    if RUN_ONLY and run["id"] not in RUN_ONLY:
        continue
    corpus = corpora[run["corpus"]]
    dur = corpus["duration_s"]
    rules = corpus["normalizations"]
    model_path = Path(run["model"])
    files = [model_path] if model_path.is_file() else sorted(p for p in model_path.rglob("*") if p.is_file())
    entry = {"id": run["id"], "corpus": run["corpus"], "engine": run["engine"], "model": run["model_label"],
             "model_files": [{"name": p.name, "size_bytes": p.stat().st_size, "sha256": sha256(p)} for p in files],
             "repetitions": []}
    for rep in range(1, REPS + 1):
        segs = []
        if run["kind"] == "whisper-cli":
            with tempfile.TemporaryDirectory() as tmp:
                prefix = Path(tmp) / "out"
                cmd = [cfg["whisper_cli"], "-m", str(model_path), "-f", corpus["audio"], "-l", corpus["language"],
                       "-t", str(THREADS), "-otxt", "-oj", "-of", str(prefix)]
                r = run_measured(cmd)
                text = prefix.with_suffix(".txt").read_text() if prefix.with_suffix(".txt").exists() else ""
                if prefix.with_suffix(".json").exists():
                    segs = [{"start": s["offsets"]["from"] / 1000, "end": s["offsets"]["to"] / 1000}
                            for s in json.loads(prefix.with_suffix(".json").read_text()).get("transcription", [])]
            t = whisper_timings(r["stderr"])
            load_s = t.get("load_time_ms", 0) / 1000
            proc_s = (t.get("total_time_ms", 0) - t.get("load_time_ms", 0)) / 1000
            release_s = None
            extra = {"timings": t}
        else:
            cmd = [cfg["python"], "-I", cfg["worker"], run["engine"], str(model_path), corpus["audio"], corpus["language"]]
            if run.get("vad"):
                cmd.append(run["vad"])
            r = run_measured(cmd)
            w = json.loads(r["stdout"]) if r["exit_code"] == 0 else {}
            text = w.get("text", "")
            segs = w.get("segments", [])
            load_s, proc_s, release_s = w.get("load_s"), w.get("process_s"), w.get("release_s")
            extra = {k: w[k] for k in ("token_timestamps", "first_token_s", "last_token_s") if k in w}
            if r["exit_code"] != 0:
                extra["stderr_tail"] = r["stderr"][-2000:]
        rates = {}
        for rule in rules:
            ref = normalize(corpus["reference"], rule)
            hyp = normalize(text, rule)
            rates[rule] = {**edit_ops(ref, hyp), "cer": cer(ref, hyp)}
        entry["repetitions"].append({
            "repetition": rep, "exit_code": r["exit_code"], "wall_s": r["wall_s"], "max_rss_kib": r["max_rss_kib"],
            "user_s": r["user_s"], "sys_s": r["sys_s"],
            "quiet_wait_s": r["quiet_wait_s"], "pre_busy_fraction": r["pre_busy_fraction"],
            "foreign_cpu_s": r["foreign_cpu_s"], "loadavg_after": r["loadavg_after"],
            "discarded_contaminated_attempts": r["discarded_contaminated_attempts"],
            "load_s": None if load_s is None else round(load_s, 4),
            "process_s": None if proc_s is None else round(proc_s, 4),
            "release_s": release_s,
            "rtf_processing": None if proc_s is None else round(proc_s / dur, 4),
            "rtf_wall": round(r["wall_s"] / dur, 4),
            "segments": len(segs),
            "segment_bounds": [[round(s["start"], 2), round(s["end"], 2)] for s in segs],
            "text_sha256": hashlib.sha256(text.strip().encode()).hexdigest(),
            "error_rates": rates, "transcript": text.strip(), **extra,
        })
        print(run["id"], rep, r["exit_code"], r["wall_s"], r["max_rss_kib"], "foreign", r["foreign_cpu_s"], "waited", r["quiet_wait_s"], "discarded", len(r["discarded_contaminated_attempts"]),
              {k: v["wer"] for k, v in rates.items()}, flush=True)
    results.append(entry)

doc = {
    "date_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
    "platform": platform.platform(), "machine": platform.machine(), "cpu_count": os.cpu_count(),
    "threads": THREADS, "repetitions": REPS,
    "corpora": {k: {kk: vv for kk, vv in v.items() if kk != "reference"} | {"reference_words_en_or_es": len(v["reference"].split())}
                for k, v in corpora.items()},
    "runs": results,
}
out_path.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n")
