import sys
from pathlib import Path
from tools.documentation.source_documents import read_document
from tools.governance.check_compliance import region, correspondence_rows
d=read_document(Path("doc/project-management/compliance-matrix.rst"))
rows=region(d,"compliance-obligations")
pref=sys.argv[1]; full=len(sys.argv)>2
for r in rows:
    if r[0].startswith(pref):
        if full: print(" | ".join(r)); print()
        else: print(r[0], r[5], "|", r[2], "|", r[4], "|", r[3][:110])
