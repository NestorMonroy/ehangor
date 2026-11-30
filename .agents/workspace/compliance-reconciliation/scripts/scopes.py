from pathlib import Path
from collections import Counter
from tools.documentation.source_documents import read_document
from tools.governance.check_compliance import region
d=read_document(Path("doc/project-management/compliance-matrix.rst"))
rows=region(d,"compliance-obligations")
c=Counter(r[4] for r in rows)
for k,v in c.items(): print(v,k)
