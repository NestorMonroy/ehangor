import re, sys
from pathlib import Path
from collections import Counter
root = Path(sys.argv[1])
STEP = re.compile(r"^(\d+)\. (.+)$", re.M)
SYS = re.compile(r"(?:^|[,;] )(?:El|el) (?:sistema|worker)\b")
def section(t, title):
    m = re.search(rf"\n## {re.escape(title)}\n(.*?)(?=\n## |\Z)", t, re.S); return m.group(1) if m else ""
subj = Counter(); rows = []
for p in sorted((root/"docs/source/requirements/use-cases").glob("uc-*.md")):
    t = p.read_text("utf-8")
    for n, s in STEP.findall(section(t, "Flujo básico")):
        if SYS.search(s): continue
        first = " ".join(s.split()[:2])
        subj[first] += 1
        rows.append((p.name[:5], n, s[:140]))
print(sum(subj.values())); print(subj.most_common(40))
for r in rows:
    if not re.match(r"(El|La) (User|Media|Mantenedor|Temporizador|uv|Sistema de archivos|Programa)", r[2]): print(r)
