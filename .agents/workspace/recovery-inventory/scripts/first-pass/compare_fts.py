"""Compara la salida de fts_segments.py con la matriz del JSON publicado (herramienta de verificación de la recuperación, no original)."""
import json,sys
raw=json.load(open(sys.argv[1])); pub=json.load(open(sys.argv[2]))
derived={tok:{q:[f"{m['transcript']}@{m['start_s']}-{m['end_s']}" for m in ms] for q,ms in qs.items()} for tok,qs in raw['runs'].items()}
ok = derived==pub['results']['matrix']
cells=sum(len(q) for q in derived.values())
print(json.dumps({"matrix_equal":ok,"tokenizers":len(derived),"cells":cells,"sqlite":raw['sqlite_version'],"python":raw['python']}))
sys.exit(0 if ok else 1)
