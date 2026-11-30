"""Compara con los lectores del repositorio la estructura de cada documento (MD antes, RST después).

Uso (desde el worktree de HEAD): python structure_compare.py OLD_ROOT NEW_ROOT doc1 doc2 ...
"""
import sys
from pathlib import Path

from tools.documentation.source_documents import read_document

old_root, new_root = Path(sys.argv[1]), Path(sys.argv[2])
total = 0
for doc in sys.argv[3:]:
    o = read_document(old_root / f"{doc}.md")
    n = read_document(new_root / f"{doc}.rst")
    out = []
    attrs = [a for a in dir(o) if not a.startswith("_") and not callable(getattr(o, a))]
    for name in sorted(set(o.regions) | set(n.regions)):
        to, tn = o.regions.get(name) or [], n.regions.get(name) or []
        co = [t.cells() for t in to]
        cn = [t.cells() for t in tn]
        if co != cn:
            out.append(f"region {name} differs: tables {len(co)}/{len(cn)} rows {[len(x) for x in co]}/{[len(x) for x in cn]}")
            for a, b in zip(co, cn):
                for i, (ra, rb) in enumerate(zip(a, b)):
                    if ra != rb:
                        out.append(f"   row {i}: {ra} | {rb}")
                        break
    tabs_o = [t.cells() for t in getattr(o, "tables", [])]
    tabs_n = [t.cells() for t in getattr(n, "tables", [])]
    if tabs_o != tabs_n:
        nd = sum(1 for a, b in zip(tabs_o, tabs_n) if a != b)
        out.append(f"tables differ: {len(tabs_o)}/{len(tabs_n)}, differing {nd}")
        for a, b in zip(tabs_o, tabs_n):
            if a != b:
                for i, (ra, rb) in enumerate(zip(a, b)):
                    if ra != rb:
                        out.append(f"   row {i}:\n      OLD {ra}\n      NEW {rb}")
                        break
                if len(a) != len(b):
                    out.append(f"   rows {len(a)} vs {len(b)}")
    total += len(out)
    print(f"{doc}: regions={sorted(o.regions)} tables={len(tabs_o)}/{len(tabs_n)} {'OK' if not out else 'DIFF'}")
    for line in out[:12]:
        print("  ", line[:600])
print("attrs:", attrs)
print("TOTAL", total)
