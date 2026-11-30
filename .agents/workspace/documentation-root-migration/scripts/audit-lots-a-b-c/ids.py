import re,sys,subprocess
from collections import Counter
PAT=re.compile(r'\b(?:UC-\d+(?:\s?[AE]\d+)?|BR-\d+|BReq-\d+|FR-[\w.-]+|SUP-[A-Z]*\d+|RNF-\d+|D-\d+|R-\d+|H-\d+|I1\d\d-\d+\w?|AC-[\w-]+|DN-\d+|ADR-\d+|RUN-[\w.-]+|S-\d+|T\d\d|E\d|[A-Z]{1,3}\d{1,2})\b|\[estado:[^\]]*\]')
tot=0
for spec in sys.argv[1:]:
    c,d=spec.split(':',1)
    md=subprocess.run(['git','show',f'{c}^:doc/{d}.md'],capture_output=True,text=True).stdout
    rst=open(f'doc/{d}.rst',encoding='utf-8').read()
    a,b=Counter(PAT.findall(md)),Counter(PAT.findall(rst))
    # quitar ocurrencias dentro de etiquetas RST/:ref: destinos (no son texto)
    if a!=b:
        lost=a-b; add=b-a
        print(d,'LOST',dict(lost) if len(lost)<15 else len(lost),'ADDED',dict(add) if len(add)<15 else len(add))
    tot+=sum(a.values())
print('identifier occurrences in MD:',tot)
