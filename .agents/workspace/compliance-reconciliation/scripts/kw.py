import sys,re
from pathlib import Path
from tools.documentation.source_documents import read_document
from tools.governance.check_compliance import region
d=read_document(Path("doc/project-management/compliance-matrix.rst"))
rows=region(d,"compliance-obligations")
pat=re.compile(sys.argv[1], re.I)
for r in rows:
    if r[0].startswith("I13"): continue
    txt=" ".join(r)
    if pat.search(txt): print(r[0], r[5], "|", r[3][:100], "\n   EV:", r[6][:400], "\n   PD:", r[7][:200])
