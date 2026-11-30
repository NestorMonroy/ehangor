"""Cuenta código en línea anidado en strong/em/a en el HTML antiguo y nuevo."""
import json
import re
import sys
from pathlib import Path

from bs4 import BeautifulSoup

old_b, new_b = Path(sys.argv[1]), Path(sys.argv[2])
res = {}
for doc in sys.argv[3:]:
    row = {}
    for tag, b in (("old", old_b), ("new", new_b)):
        s = BeautifulSoup((b / f"{doc}.html").read_text(encoding="utf-8"), "lxml")
        a = s.find("article", attrs={"role": "main"})
        se, ln = [], []
        for c in a.find_all("code"):
            if c.find_parent("pre"):
                continue
            t = re.sub(r"\s+", " ", c.get_text(" ")).strip()
            if c.find_parent(["strong", "em"]):
                se.append(t)
            elif c.find_parent("a") and not c.find_parent("a").get("href", "").endswith((".json", ".csv", ".txt", ".py")):
                ln.append(t)
        row[tag] = {"in_strong_em": se, "in_link": ln}
    row["smart_risk"] = [t for t in row["old"]["in_strong_em"] if re.search(r"--|'|\"|\.\.\.", t)]
    res[doc] = row
json.dump(res, open(sys.argv[0].replace(".py", ".out.json"), "w"), ensure_ascii=False, indent=1)
tot = [0, 0, 0, 0]
for d, r in res.items():
    o1, o2, n1, n2 = (len(r["old"]["in_strong_em"]), len(r["old"]["in_link"]),
                      len(r["new"]["in_strong_em"]), len(r["new"]["in_link"]))
    tot = [x + y for x, y in zip(tot, (o1, o2, n1, n2))]
    if o1 or o2 or n1 or n2:
        print(f"{d:55s} code-in-strong/em old={o1} new={n1}  code-in-link old={o2} new={n2}  smart={r['smart_risk']}")
print("TOTAL", tot)
