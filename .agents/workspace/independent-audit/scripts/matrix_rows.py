import re,sys,json
t=open('/tmp/w141-audit/doc/project-management/compliance-matrix.rst',encoding='utf-8').read().split('\n')
rows=[];cur=None
for i,l in enumerate(t,1):
    m=re.match(r'^   \* - (I141-\S+)$',l)
    if m:
        cur={'id':m.group(1),'line':i,'f':[]};rows.append(cur);continue
    if re.match(r'^   \* - ',l): cur=None;continue
    if cur is not None:
        m2=re.match(r'^     - (.*)$',l)
        if m2: cur['f'].append(m2.group(1))
        elif l.startswith('       ') and cur['f']: cur['f'][-1]+=' '+l.strip()
        elif l.strip()=='' : pass
        else: cur=None
json.dump(rows,open('/tmp/audit141-scripts/rows.json','w'),ensure_ascii=False)
from collections import Counter
print(len(rows),Counter(r['f'][4] if len(r['f'])>4 else '?' for r in rows))
for r in rows:
    if len(r['f'])!=7: print('bad',r['id'],len(r['f']))
