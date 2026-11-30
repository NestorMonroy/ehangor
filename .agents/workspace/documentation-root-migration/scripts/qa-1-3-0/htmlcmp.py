import sys, re, collections, html, posixpath
from html.parser import HTMLParser
from pathlib import Path

class P(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True); s.depth=0; s.inmain=False; s.text=[]; s.links=[]; s.skip=0; s.stack=[]
    def handle_starttag(s,t,a):
        a=dict(a)
        if t=='article' and a.get('role')=='main': s.inmain=True; s.mdepth=0
        if s.inmain:
            if t in('script','style'): s.skip+=1
            if t=='a' and a.get('href') and 'headerlink' not in (a.get('class') or ''):
                s.links.append(a['href'])
            if t=='a' and 'headerlink' in (a.get('class') or ''): s.skip+=1; s.stack.append('hl')
            else: s.stack.append(t)
    def handle_endtag(s,t):
        if s.inmain and s.stack:
            x=s.stack.pop()
            if x=='hl': s.skip-=1
            if t in('script','style'): s.skip-=1
        if t=='article': s.inmain=False
    def handle_data(s,d):
        if s.inmain and not s.skip: s.text.append(d)

def read(p):
    x=P(); x.feed(Path(p).read_text('utf-8')); return ''.join(x.text), x.links

def norm_link(h, page):
    if h.startswith(('http','mailto')): return h
    path, _, frag = h.partition('#')
    if not path: return '#'+'(self)'
    full = posixpath.normpath(posixpath.join(posixpath.dirname(page), path))
    return full  # ignore fragment (ids differ by design)

def toks(t):
    return re.findall(r"\S+", t.replace('¶',''))

a_root, b_root = Path(sys.argv[1]), Path(sys.argv[2])
pages = sys.argv[3:]
for page in pages:
    pa, pb = a_root/page, b_root/page
    if not pa.exists() or not pb.exists(): print('MISSING', page, pa.exists(), pb.exists()); continue
    ta, la = read(pa); tb, lb = read(pb)
    ca, cb = collections.Counter(toks(ta)), collections.Counter(toks(tb))
    lost = ca - cb; added = cb - ca
    na=collections.Counter(norm_link(h,page) for h in la); nb=collections.Counter(norm_link(h,page) for h in lb)
    ll = na-nb; la2 = nb-na
    if lost or added or ll or la2:
        print('==', page, 'tokens', sum(ca.values()), sum(cb.values()))
        if lost: print('  LOST', dict(lost.most_common(40)))
        if added: print('  ADDED', dict(added.most_common(40)))
        if ll: print('  LINKS LOST', dict(ll))
        if la2: print('  LINKS ADDED', dict(la2))
