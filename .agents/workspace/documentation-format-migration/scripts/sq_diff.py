"""Diferencias de texto entre dos construcciones HTML (con y sin smartquotes)."""
import sys, re, html
from pathlib import Path
from html.parser import HTMLParser
class T(HTMLParser):
    def __init__(s):
        super().__init__(); s.parts=[]; s.skip=0; s.code=0
    def handle_starttag(s, tag, a):
        if tag in ("script","style"): s.skip+=1
    def handle_endtag(s, tag):
        if tag in ("script","style"): s.skip-=1
    def handle_data(s, d):
        if not s.skip: s.parts.append(d)
def text(p):
    t=T(); t.feed(p.read_text("utf-8")); return "".join(t.parts)
a, b = Path(sys.argv[1]), Path(sys.argv[2])
import difflib
total=0; out=[]
for f in sorted(a.rglob("*.html")):
    rel=f.relative_to(a)
    if rel.parts[0] in ("_static","genindex.html","search.html"): continue
    ta, tb = text(f), text(b/rel)
    if ta==tb: continue
    sm=difflib.SequenceMatcher(None, ta, tb, autojunk=False)
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op=="equal": continue
        ctx=tb[max(0,j1-40):j2+40].replace("\n"," ")
        out.append((str(rel), ta[i1:i2], tb[j1:j2], ctx)); total+=1
for r in out: print(r)
print("TOTAL", total, file=sys.stderr)
