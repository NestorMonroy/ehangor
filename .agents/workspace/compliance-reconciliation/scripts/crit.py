from pathlib import Path
from tools.documentation.source_documents import read_document
from tools.governance.check_compliance import table
d=read_document(Path("doc/project-management/compliance-matrix.rst"))
for r in table(d,"compliance-criteria"):
    if r[2].strip("`")!="SATISFIED": print(r[0], r[2], "|", r[1][:100], "||", r[4][:200])
