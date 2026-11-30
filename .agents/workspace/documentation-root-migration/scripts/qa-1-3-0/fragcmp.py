import sys, re, collections, posixpath
from html.parser import HTMLParser
from pathlib import Path

class Ids(HTMLParser):
    """Map id -> text of heading owning it (section id or element id)."""
    def __init__(s):
        super().__init__(convert_charrefs=True); s.ids={}; s.pending=[]; s.inh=None; s.htext=[]; s.stack=[]
    def handle_starttag(s,t,a):
        a=dict(a)
        if a.get('id'): s.pending.append(a['id']) if t in ('section','span','div') else s.ids.setdefault(a['id'], '<'+t+'>')
        if re.fullmatch(r'h[1-6]',t): s.inh=t; s.htext=[]
    def handle_endtag(s,t):
        if t==s.inh:
            txt=''.join(s.htext).replace('¶','').replace('#','').strip()
            for i in s.pending: s.ids.setdefault(i, txt)
            s.pending=[]; s.inh=None
    def handle_data(s,d):
        if s.inh: s.htext.append(d)

class Links(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True); s.inmain=False; s.links=[]
    def handle_starttag(s,t,a):
        a=dict(a)
        if t=='article' and a.get('role')=='main': s.inmain=True
        if s.inmain and t=='a' and a.get('href') and 'headerlink' not in (a.get('class') or ''): s.links.append(a['href'])
    def handle_endtag(s,t):
        if t=='article': s.inmain=False

cache={}
def ids(root, page):
    k=(root,page)
    if k not in cache:
        p=Path(root)/page
        x=Ids(); 
        if p.exists(): x.feed(p.read_text('utf-8'))
        cache[k]=x.ids
    return cache[k]

def resolve(root, page, h):
    if h.startswith(('http','mailto')) or '#' not in h: return None
    path, _, frag = h.partition('#')
    target = posixpath.normpath(posixpath.join(posixpath.dirname(page), path)) if path else page
    m = ids(root, target)
    return (target, m.get(frag, 'UNRESOLVED:'+frag))

a_root, b_root = sys.argv[1], sys.argv[2]
bad=0
for page in sys.argv[3:]:
    out=[]
    for root in (a_root, b_root):
        x=Links(); x.feed((Path(root)/page).read_text('utf-8'))
        out.append(collections.Counter(r for r in (resolve(root,page,h) for h in x.links) if r))
    lost, added = out[0]-out[1], out[1]-out[0]
    unres=[r for r in out[1] if r[1].startswith('UNRESOLVED')]
    if lost or added or unres:
        bad+=1; print('==',page); 
        if lost: print('  LOST',dict(lost))
        if added: print('  ADDED',dict(added))
        if unres: print('  UNRESOLVED-AFTER',unres)
print('pages with differences:',bad)
