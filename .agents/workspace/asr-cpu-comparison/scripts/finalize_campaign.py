"""Condense the raw campaign output into the versioned evidence JSON (research only).

Usage: python3 -I finalize_campaign.py <raw.json> <campaign.json> <provenance.json> <out.json>
"""
import hashlib
import json
import statistics
import sys
from pathlib import Path

raw = json.loads(Path(sys.argv[1]).read_text())
cfg = json.loads(Path(sys.argv[2]).read_text())
prov = json.loads(Path(sys.argv[3]).read_text())
out_path = Path(sys.argv[4])


def med(xs):
    xs = [x for x in xs if x is not None]
    return round(statistics.median(xs), 4) if xs else None


def rng(xs):
    xs = [x for x in xs if x is not None]
    return [round(min(xs), 4), round(max(xs), 4)] if xs else None


runs = []
for r in raw["runs"]:
    reps = r["repetitions"]
    dur = raw["corpora"][r["corpus"]]["duration_s"]
    first = reps[0]
    rules = list(first["error_rates"])
    clean = [x for x in reps if x["foreign_cpu_s"] <= max(0.5, 0.10 * (x["user_s"] + x["sys_s"]))]
    summary = {
        "repetitions": len(reps),
        "exit_codes": [x["exit_code"] for x in reps],
        "identical_transcripts": len({x["text_sha256"] for x in reps}) == 1,
        "contaminated_repetitions": sum(1 for x in reps if x.get("discarded_contaminated_attempts")),
        "foreign_cpu_s": [x["foreign_cpu_s"] for x in reps],
        "clean_repetitions": len(clean),
        "rtf_processing_clean_median": med([x["rtf_processing"] for x in clean]),
        "load_s_clean_median": med([x["load_s"] for x in clean]),
        "load_s_median": med([x["load_s"] for x in reps]), "load_s_range": rng([x["load_s"] for x in reps]),
        "release_s_median": med([x["release_s"] for x in reps]),
        "rtf_processing_median": med([x["rtf_processing"] for x in reps]),
        "rtf_processing_range": rng([x["rtf_processing"] for x in reps]),
        "rtf_wall_median": med([x["rtf_wall"] for x in reps]),
        "rtf_cpu_median": med([(x["user_s"] + x["sys_s"]) / dur for x in reps]),
        "rtf_cpu_range": rng([(x["user_s"] + x["sys_s"]) / dur for x in reps]),
        "max_rss_mib_median": round(statistics.median(x["max_rss_kib"] for x in reps) / 1024, 1),
        "max_rss_mib_range": [round(min(x["max_rss_kib"] for x in reps) / 1024, 1), round(max(x["max_rss_kib"] for x in reps) / 1024, 1)],
        "segments": first["segments"],
        "error_rates": {rule: first["error_rates"][rule] for rule in rules},
        "error_rates_identical_across_repetitions": all(x["error_rates"] == first["error_rates"] for x in reps),
    }
    runs.append({"id": r["id"], "corpus": r["corpus"], "engine": r["engine"], "model": r["model"],
                 "model_files": r["model_files"], "summary": summary,
                 "segment_bounds_rep1": first["segment_bounds"],
                 "transcript_rep1": first["transcript"],
                 "repetitions_raw": [{k: x.get(k) for k in ("repetition", "exit_code", "wall_s", "max_rss_kib", "user_s", "sys_s",
                                                            "load_s", "process_s", "release_s", "rtf_processing", "rtf_wall",
                                                            "foreign_cpu_s", "quiet_wait_s", "pre_busy_fraction", "loadavg_after",
                                                            "text_sha256")} for x in reps],
                 "verdict_candidate": prov["verdicts"].get(r["id"], prov["verdicts"]["default"])})

doc = {
    "experiment": prov["experiment"],
    "date_utc": raw["date_utc"],
    "environment": {"platform": raw["platform"], "machine": raw["machine"], "cpu_count": raw["cpu_count"],
                    "threads": raw["threads"], **prov["environment"]},
    "provenance": prov["provenance"],
    "corpora": {k: {**{kk: vv for kk, vv in v.items() if kk not in ("audio",)}, **prov["corpora"].get(k, {})}
                for k, v in raw["corpora"].items()},
    "method": prov["method"],
    "runs": runs,
    "not_executed": prov["not_executed"],
}
out_path.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n")
print(out_path, out_path.stat().st_size)
