"""Tokens del HTML cuyo carácter tipográfico no está en la fuente RST."""
import re, sys, collections
from pathlib import Path
from html.parser import HTMLParser
TYPO = {"–": "--", "—": "---", "…": "...", "“": '"', "”": '"', "‘": "'", "’": "'"}
class T(HTMLParser):
    def __init__(s):
        super().__init__(); s.parts=[]; s.skip=0; s.inmain=0
    def handle_starttag(s, tag, a):
        if tag in ("script","style","code","pre"): s.skip+=1
        if tag == "article" and ("role", "main") in a: s.inmain+=1
        elif tag == "article" and s.inmain: s.inmain+=1
    def handle_endtag(s, tag):
        if tag in ("script","style","code","pre"): s.skip-=1
        if tag == "article" and s.inmain: s.inmain-=1
    def handle_data(s, d):
        if not s.skip and s.inmain: s.parts.append(d)
html_root, src_root = Path(sys.argv[1]), Path(sys.argv[2])
found = collections.Counter(); where = collections.defaultdict(set)
for src in sorted(src_root.rglob("*.rst")):
    rel = src.relative_to(src_root).with_suffix(".html")
    page = html_root / rel
    if not page.is_file(): continue
    t = T(); t.feed(page.read_text("utf-8")); text = " ".join(t.parts)
    source = src.read_text("utf-8")
    for tok in re.findall(r"\S*[–—…“”‘’«»]\S*", text):
        if tok in source: continue
        ascii_tok = "".join(TYPO.get(c, c) for c in tok)
        found[ascii_tok] += 1; where[ascii_tok].add(str(rel))
for tok, n in found.most_common():
    print(n, repr(tok), sorted(where[tok])[:3])
print("TOTAL", sum(found.values()), "distinct", len(found), file=sys.stderr)
