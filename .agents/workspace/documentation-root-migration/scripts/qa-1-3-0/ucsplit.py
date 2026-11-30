import sys, collections
from pathlib import Path
sys.path.insert(0, sys.argv[1])
from tools.requirements.requirements_sources import Sources
s=Sources(Path(sys.argv[1]))
rows,probs=s.use_cases()
alt=sum(r.alternatives for r in rows); exc=sum(r.exceptions for r in rows)
defs=collections.Counter(r.definition for r in rows)
print('UC',len(rows),'alt',alt,'exc',exc,'defs',dict(defs),'problems',len(probs))
