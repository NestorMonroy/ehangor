import csv,io,sys
from pathlib import Path
p=Path('doc/engineering/document-disposition.csv'); text=p.read_text(encoding='utf-8')
rows=list(csv.reader(io.StringIO(text))); h=rows[0]; n=0
for r in rows[1:]:
    path=r[0]
    if path.endswith('.md') and not (Path('doc')/path).exists() and (Path('doc')/path[:-3]).with_suffix('.rst').exists():
        r[0]=path[:-3]+'.rst'; r[h.index('conversion')]='CONVERTED'; n+=1
out=io.StringIO(); w=csv.writer(out,lineterminator='\n'); w.writerows(rows)
p.write_text(out.getvalue(),encoding='utf-8'); print('synced',n)
