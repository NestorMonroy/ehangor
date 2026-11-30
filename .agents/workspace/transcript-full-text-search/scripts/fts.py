import json, re, hashlib, sys
src = open(sys.argv[1], encoding="utf-8").read()
res = json.load(open(sys.argv[2], encoding="utf-8"))
summary = json.load(open(sys.argv[3], encoding="utf-8"))
ns = {}
seg_block = src[src.index("SEGMENTS = ["):src.index("QUERIES = [")]
q_block = src[src.index("QUERIES = ["):src.index("def run(")]
exec(seg_block, ns); exec(q_block, ns)
matrix = {}
for tok, runs in res["runs"].items():
    matrix[tok] = {q: ([f'{r["transcript"]}@{r["start_s"]}-{r["end_s"]}' for r in v] if isinstance(v, list) else v) for q, v in runs.items()}
out = {
  "experiment": {
    "id": "transcript-full-text-search",
    "nature": "isolated research experiment (ehangor 1.4.2, section 126); not product code, not a product dependency",
    "question": summary["question"],
    "finding": "SR-13 of the search and retrieval analysis (section 9.2)",
    "date_utc": "2026-11-29 (file times 20:57-20:58 of /tmp/exp142/retrieval/fts)",
    "evidence_level": "Ejecutado",
    "persisted_by": "corrections front of the 1.4.2 run (QA142-S-06), transcribed from the disposable files listed in provenance; no value was recomputed"
  },
  "environment": summary["environment"],
  "provenance": {
    "script": {"path": "/tmp/exp142/retrieval/scripts/fts_segments.py", "sha256": hashlib.sha256(src.encode("utf-8")).hexdigest()},
    "raw_result": {"path": "/tmp/exp142/retrieval/fts/fts-result.json", "sha256": hashlib.sha256(open(sys.argv[2],"rb").read()).hexdigest()},
    "summary": {"path": "/tmp/exp142/retrieval/fts-evidence.json", "sha256": hashlib.sha256(open(sys.argv[3],"rb").read()).hexdigest()},
    "note": "the /tmp/exp142 files are disposable; this JSON is the durable copy"
  },
  "corpus": {
    "description": summary["corpus"],
    "segments": [{"transcript": i, "language": l, "start_s": s, "end_s": e, "text": t} for (i, l, s, e, t) in ns["SEGMENTS"]]
  },
  "method": {
    "engine": "SQLite FTS5 virtual table (text indexed; transcript_id, language, start_s, end_s unindexed)",
    "query": "SELECT ... WHERE seg MATCH ? [AND language = ?] ORDER BY bm25(seg) LIMIT 3",
    "tokenizers": list(res["runs"].keys()),
    "queries": [{"id": n, "match": q, "language_filter": l} for (n, q, l) in ns["QUERIES"]]
  },
  "results": {
    "format": "per tokenizer and query: list of matched segments as transcript@start_s-end_s (empty list = not found)",
    "matrix": matrix,
    "observations": summary["results"]
  },
  "limitations": summary["limitations"]
}
print(json.dumps(out, ensure_ascii=False, indent=1))
