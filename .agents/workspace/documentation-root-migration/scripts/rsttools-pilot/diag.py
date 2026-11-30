import json, sys
from pathlib import Path
from tools.documentation.compare_conversion import Side, structure_view
a=Side(Path('/tmp/pilot130/md-corrected'),Path('docs/source')); b=Side(Path('/tmp/pilot130/repo'),Path('docs/source'))
docs=sorted({l.split(':')[0] for l in open('/tmp/pilot130/compare.log') if 'readers/' in l})
for d in docs:
    x=structure_view(a.read(d),a); y=structure_view(b.read(d),b)
    for k in x:
        if x[k]!=y[k]:
            if isinstance(x[k],list):
                sx=[json.dumps(i,ensure_ascii=False) for i in x[k]]; sy=[json.dumps(i,ensure_ascii=False) for i in y[k]]
                print(d,k,'A-B',[i[:250] for i in sx if i not in sy][:2],'B-A',[i[:250] for i in sy if i not in sx][:2])
            else:
                print(d,k,{kk:(str(x[k].get(kk))[:150],str(y[k].get(kk))[:150]) for kk in set(x[k])|set(y[k]) if x[k].get(kk)!=y[k].get(kk)})
