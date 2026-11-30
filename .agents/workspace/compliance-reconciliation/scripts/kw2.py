import sys,re
from pathlib import Path
from tools.documentation.source_documents import read_document
from tools.governance.check_compliance import region, table
d=read_document(Path("doc/project-management/compliance-matrix.rst"))
rows=region(d,"compliance-obligations")+[r+["",""," "] for r in []]
pat=re.compile(sys.argv[1], re.I)
for r in rows:
    if pat.search(r[6]+" "+r[7]): print(r[0], r[5], "|", r[3][:70], "\n   EV:", r[6][:500], "\n   PD:", r[7][:300])
for r in table(d,"compliance-criteria"):
    if pat.search(" ".join(r)): print("CRIT", r[0], r[2], r[1][:80], "|", r[3][:300], "|", r[4][:200])
