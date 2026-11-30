import json, sys
from pathlib import Path
from tools.documentation.compare_conversion import Side, structure_view
a=Side(Path('/tmp/pilot130/md-corrected'),Path('docs/source')); b=Side(Path('/tmp/pilot130/repo'),Path('docs/source'))
for d in sys.argv[1:]:
    x=structure_view(a.read(d),a)['tables']; y=structure_view(b.read(d),b)['tables']
    xs=[t for t in x if t not in y]; ys=[t for t in y if t not in x]
    for t1,t2 in zip(xs,ys):
        for r1,r2 in zip(t1[3],t2[3]):
            if r1!=r2:
                for c1,c2 in zip(r1,r2):
                    if c1!=c2: print(d,'|',c1[:300],'||',c2[:300])
                break
