import shutil,subprocess,sys
from pathlib import Path
sys.path.insert(0,'/tmp/wt121-engineering')
from tests.tools.requirements.test_rst_negative_cases import EDITS, FORMATS, prepare, edit, verify
import tempfile
for case in EDITS:
    if case[3]!=2: continue
    for f in FORMATS:
        t=Path(tempfile.mkdtemp())
        root,doc,suf=prepare(t,f); edit(root,doc,case[1],suf,*case[2][f])
        r=verify(root,doc); print(case[0],f,r.returncode,r.stdout.strip().splitlines()[0][-110:])
