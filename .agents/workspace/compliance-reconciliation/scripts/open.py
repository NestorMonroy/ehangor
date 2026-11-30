from pathlib import Path
from tools.documentation.source_documents import read_document
from tools.governance.check_compliance import region
d=read_document(Path("doc/project-management/compliance-matrix.rst"))
rows=region(d,"compliance-obligations")
for r in rows:
    if r[5].strip("`")!="SATISFIED":
        print(r[0], r[5], "|", r[4], "|", r[3][:90], "||", r[7][:260]); 
