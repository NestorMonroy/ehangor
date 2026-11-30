"""Diferencial estático entre dos inventarios de apk_inventory.py. Uso: apk_diff.py DIR_A DIR_B SALIDA.json"""
import json, sys
from pathlib import Path
a, b, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
load = lambda d, n: json.loads((d / f"{n}.json").read_text("utf-8"))
def classify(x, y):
    return {"added": sorted(y - x), "removed": sorted(x - y), "equivalent": len(x & y)}
ma, mb = load(a, "manifest"), load(b, "manifest")
comp = lambda m: {f"{c['kind']}:{c['name']}": json.dumps(c, sort_keys=True) for c in m["components"]}
ca, cb = comp(ma), comp(mb)
sa = {s["id"]: s["values"].get("es") or s["values"].get("") for s in load(a, "strings")}
sb = {s["id"]: s["values"].get("es") or s["values"].get("") for s in load(b, "strings")}
pref = lambda d: {json.dumps(i, sort_keys=True, ensure_ascii=False) for p in load(d, "xml")["preferences"] for i in p["items"]}
da, db = load(a, "dex")["own_classes"], load(b, "dex")["own_classes"]
assets = lambda d: {x["name"]: x["sha256"] for x in load(d, "assets")}
aa, ab = assets(a), assets(b)
result = {
    "manifest": {
        "version": [ma["version_name"], mb["version_name"]],
        "permissions": classify(set(ma["permissions"]), set(mb["permissions"])),
        "components": {**classify(set(ca), set(cb)), "modified": sorted(k for k in set(ca) & set(cb) if ca[k] != cb[k])},
        "metadata": classify({json.dumps(x) for x in ma["metadata"]}, {json.dumps(x) for x in mb["metadata"]}),
        "certificates": [ma["certificates"], mb["certificates"]],
    },
    "strings": {**classify(set(sa), set(sb)), "modified_by_id": sorted((k, sa[k], sb[k]) for k in set(sa) & set(sb) if sa[k] != sb[k])},
    "string_values": classify({v for v in sa.values() if v}, {v for v in sb.values() if v}),
    "preferences": classify(pref(a), pref(b)),
    "own_classes": {**classify(set(da), set(db)), "modified": sorted(k for k in set(da) & set(db) if da[k] != db[k])},
    "assets": {**classify(set(aa), set(ab)), "modified": sorted(k for k in set(aa) & set(ab) if aa[k] != ab[k])},
}
out.write_text(json.dumps(result, ensure_ascii=False, indent=1), "utf-8")
json.loads(out.read_text("utf-8"))
s = result
print("permisos +", len(s["manifest"]["permissions"]["added"]), "-", len(s["manifest"]["permissions"]["removed"]))
print("componentes +", s["manifest"]["components"]["added"], "-", s["manifest"]["components"]["removed"], "mod", s["manifest"]["components"]["modified"])
print("metadata +", s["manifest"]["metadata"]["added"], "-", s["manifest"]["metadata"]["removed"])
print("strings ids +", len(s["strings"]["added"]), "-", len(s["strings"]["removed"]), "mod", len(s["strings"]["modified_by_id"]), "| valores es + ", len(s["string_values"]["added"]), "-", len(s["string_values"]["removed"]))
print("preferencias +", len(s["preferences"]["added"]), "-", len(s["preferences"]["removed"]))
print("clases propias +", len(s["own_classes"]["added"]), "-", len(s["own_classes"]["removed"]), "mod", len(s["own_classes"]["modified"]), "eq", s["own_classes"]["equivalent"])
print("assets +", s["assets"]["added"], "-", s["assets"]["removed"], "mod", s["assets"]["modified"])
