"""Copia los artefactos conservados (PRESERVED/PENDING) a .agents/workspace y devuelve su lista por actividad."""
import csv, hashlib, json, os, shutil, sys
from collections import defaultdict
classified, root, out_json = sys.argv[1:4]
ROLE = {"findings": "finding", "scripts": "script", "results": "result", "runs": "result", "configuration": "configuration", "transfer": "pending-transfer", "doc": "finding", "sandbox": "result", "README.md": "finding"}
acts = defaultdict(dict)
errors = 0
for r in csv.DictReader(open(classified, encoding="utf-8"), delimiter="\t"):
    if r["disposition"] not in ("PRESERVED_AS_EVIDENCE", "PENDING_INTEGRATION"):
        continue
    dest = r["destination"]
    act, rel = dest.split("/", 1)
    target = os.path.join(root, dest)
    entry = acts[act].get(rel)
    if entry:
        if entry["sha256"] != r["sha256"]:
            print("CONFLICT", dest, r["path"]); errors += 1
        else:
            entry["origin"].append(r["path"])
        continue
    os.makedirs(os.path.dirname(target), exist_ok=True)
    shutil.copyfile(r["path"], target)
    sha = hashlib.sha256(open(target, "rb").read()).hexdigest()
    assert sha == r["sha256"], target
    first = rel.split("/")[0]
    if act == "recovery-inventory":
        first = "transfer"
    acts[act][rel] = {"path": rel, "role": ROLE.get(first, "result"), "origin": [r["path"]], "sha256": sha,
                      "size_bytes": os.path.getsize(target), "registered_in": [], "verification": "NO_REGISTERED_HASH",
                      "disposition": r["disposition"], "justification": r["justification"]}
json.dump({a: list(v.values()) for a, v in sorted(acts.items())}, open(out_json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print({a: len(v) for a, v in acts.items()})
sys.exit(1 if errors else 0)
