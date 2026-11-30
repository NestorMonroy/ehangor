import sys, collections, re
from html.parser import HTMLParser
from pathlib import Path
class T(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True); s.inmain=False; s.c=collections.Counter(); s.merm=[]; s.inm=False; s.buf=[]
    def handle_starttag(s,t,a):
        a=dict(a)
        if t=='article' and a.get('role')=='main': s.inmain=True
        if not s.inmain: return
        cls=a.get('class') or ''
        if t in ('table','tr','td','th','pre','li','ol','ul','code','strong','em','h1','h2','h3','h4','h5','h6','blockquote','dl','img','hr'): s.c[t]+=1
        if 'mermaid' in cls.split() or t=='pre' and 'mermaid' in cls: s.c['mermaid']+=1; s.inm=True; s.buf=[]
    def handle_endtag(s,t):
        if t=='article': s.inmain=False
        if s.inm and t in ('pre','div'): s.merm.append(re.sub(r'\s+',' ',''.join(s.buf)).strip()); s.inm=False
    def handle_data(s,d):
        if s.inm: s.buf.append(d)
def read(p):
    x=T(); x.feed(Path(p).read_text('utf-8')); return x
a,b=sys.argv[1],sys.argv[2]
for page in sys.argv[3:]:
    x,y=read(f'{a}/{page}'),read(f'{b}/{page}')
    keys=sorted(set(x.c)|set(y.c))
    d={k:(x.c[k],y.c[k]) for k in keys if x.c[k]!=y.c[k]}
    if d or x.merm!=y.merm: print(page,d,'MERMAID-DIFF' if x.merm!=y.merm else '', len(x.merm))
