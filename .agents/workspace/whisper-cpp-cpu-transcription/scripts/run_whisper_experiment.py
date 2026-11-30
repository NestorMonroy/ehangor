"""Isolated whisper.cpp CPU transcription experiment (research only, not product code).

Usage: python3 -I run_whisper_experiment.py <whisper-cli> <audio.wav> <manifest.json> <out.json> <model>...
Each repetition is a fresh process; peak resident memory comes from os.wait4 (ru_maxrss).
"""
import datetime, hashlib, json, os, platform, re, signal, subprocess, sys, tempfile, time
from pathlib import Path

cli, audio, manifest_path, out_path = map(Path, sys.argv[1:5])
models = [Path(m) for m in sys.argv[5:]]
REPS = 3
THREADS = 2
manifest = json.loads(manifest_path.read_text())
reference = manifest["stream"]["reference"]


def normalize(text):
    # Manifest rule: lowercase; hyphen -> space; keep a-z 0-9 apostrophe space; collapse.
    text = text.lower().replace("-", " ")
    text = re.sub(r"[^a-z0-9' ]", " ", text)
    return text.split()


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
            s += ref[i - 1] != hyp[j - 1]; i -= 1; j -= 1
        elif i > 0 and d[i][j] == d[i - 1][j] + 1:
            dl += 1; i -= 1
        else:
            ins += 1; j -= 1
    return {"substitutions": s, "deletions": dl, "insertions": ins, "reference_words": n,
            "wer": round((s + dl + ins) / n, 4)}


def cer(ref_words, hyp_words):
    r, h = list(" ".join(ref_words)), list(" ".join(hyp_words))
    prev = list(range(len(h) + 1))
    for i in range(1, len(r) + 1):
        cur = [i] + [0] * len(h)
        for j in range(1, len(h) + 1):
            cur[j] = min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (r[i - 1] != h[j - 1]))
        prev = cur
    return round(prev[-1] / len(r), 4)


def timings(stderr):
    out = {}
    for key in ("load time", "mel time", "sample time", "encode time", "decode time", "batchd time",
                "prompt time", "total time"):
        m = re.search(rf"whisper_print_timings:\s+{key}\s*=\s*([0-9.]+) ms", stderr)
        if m:
            out[key.replace(" ", "_") + "_ms"] = float(m.group(1))
    sysinfo = re.search(r"system_info: (.*)", stderr)
    return out, (sysinfo.group(1).strip() if sysinfo else None)


def run_measured(cmd, cancel_after=None):
    t0 = time.monotonic()
    with tempfile.TemporaryFile("w+") as fo, tempfile.TemporaryFile("w+") as fe:
        proc = subprocess.Popen(cmd, stdout=fo, stderr=fe, text=True)
        cancel = None
        if cancel_after is not None:
            time.sleep(cancel_after)
            sent = time.monotonic()
            proc.send_signal(signal.SIGINT)
            cancel = {"signal": "SIGINT", "sent_after_s": round(sent - t0, 3)}
        _, status, rusage = os.wait4(proc.pid, 0)
        end = time.monotonic()
        proc.returncode = os.waitstatus_to_exitcode(status)
        fo.seek(0); fe.seek(0)
        out, err = fo.read(), fe.read()
    if cancel:
        cancel["exit_latency_s"] = round(end - t0 - cancel["sent_after_s"], 3)
    return {"exit_code": proc.returncode, "wall_s": round(end - t0, 3),
            "max_rss_kib": rusage.ru_maxrss, "user_s": round(rusage.ru_utime, 3),
            "sys_s": round(rusage.ru_stime, 3), "stdout": out, "stderr": err, "cancel": cancel}


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


audio_sha = sha256(audio)
duration = manifest["stream"]["duration_s"]
ref_words = normalize(reference)
results = {"models": []}
system_info = None
for model in models:
    entry = {"file": model.name, "size_bytes": model.stat().st_size, "sha256": sha256(model), "repetitions": []}
    for rep in range(1, REPS + 1):
        with tempfile.TemporaryDirectory() as tmp:
            prefix = Path(tmp) / "out"
            cmd = [str(cli), "-m", str(model), "-f", str(audio), "-l", "en", "-t", str(THREADS),
                   "-otxt", "-oj", "-of", str(prefix)]
            r = run_measured(cmd)
            text = prefix.with_suffix(".txt").read_text() if prefix.with_suffix(".txt").exists() else ""
            segs = []
            if prefix.with_suffix(".json").exists():
                segs = json.loads(prefix.with_suffix(".json").read_text()).get("transcription", [])
        t, system_info = timings(r["stderr"])
        hyp = normalize(text)
        proc_ms = t.get("total_time_ms", 0) - t.get("load_time_ms", 0)
        last_end = segs[-1]["offsets"]["to"] / 1000 if segs else None
        monotonic = all(s["offsets"]["from"] <= s["offsets"]["to"] for s in segs) and all(
            a["offsets"]["to"] <= b["offsets"]["from"] + 1 for a, b in zip(segs, segs[1:]))
        entry["repetitions"].append({
            "repetition": rep, "exit_code": r["exit_code"], "wall_s": r["wall_s"],
            "max_rss_kib": r["max_rss_kib"], "user_s": r["user_s"], "sys_s": r["sys_s"],
            "timings": t,
            "rtf_processing": round(proc_ms / 1000 / duration, 4),
            "rtf_wall": round(r["wall_s"] / duration, 4),
            "segments": len(segs), "last_segment_end_s": last_end,
            "segment_offsets_monotonic": monotonic,
            "text_sha256": hashlib.sha256(text.encode()).hexdigest(),
            "error_rates": {**edit_ops(ref_words, hyp), "cer": cer(ref_words, hyp)},
            "transcript": text.strip(),
        })
    # Cancellation probe: SIGINT shortly after start, three times.
    entry["cancellation"] = []
    for rep in range(1, REPS + 1):
        cmd = [str(cli), "-m", str(model), "-f", str(audio), "-l", "en", "-t", str(THREADS), "-np"]
        r = run_measured(cmd, cancel_after=3.0)
        entry["cancellation"].append({"repetition": rep, "exit_code": r["exit_code"], "wall_s": r["wall_s"],
                                      **r["cancel"], "stdout_chars": len(r["stdout"])})
    results["models"].append(entry)

results.update({
    "date_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
    "system_info": system_info,
    "platform": platform.platform(), "machine": platform.machine(),
    "cpu_count": os.cpu_count(), "threads": THREADS, "repetitions_per_model": REPS,
    "audio": {"path_role": "concatenated stream (not versioned)", "sha256": audio_sha, "duration_s": duration},
    "reference_normalization": manifest["wer_normalization"],
})
out_path.write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n")
for m in results["models"]:
    for r in m["repetitions"]:
        print(m["file"], r["repetition"], r["exit_code"], r["timings"].get("load_time_ms"), r["rtf_processing"],
              r["max_rss_kib"], r["error_rates"]["wer"], r["error_rates"]["cer"])
    for c in m["cancellation"]:
        print(m["file"], "cancel", c)
