"""Compare the rendered HTML of a document before (Markdown) and after (RST).

Usage: htmlcmp.py OLD_BUILD NEW_BUILD OLD_PAGE NEW_PAGE  (pages relative, .html)
Prints a JSON report with differences in text, links, tables, lists, code,
mermaid, headings and strong/em.
"""

import difflib
import json
import posixpath
import re
import sys
from functools import lru_cache
from pathlib import Path

from bs4 import BeautifulSoup, NavigableString, Tag


@lru_cache(maxsize=None)
def load(build: str, page: str):
    path = Path(build) / page
    if not path.is_file():
        return None
    soup = BeautifulSoup(path.read_text(encoding="utf-8"), "html.parser")
    art = soup.find("article", attrs={"role": "main"})
    for a in art.select("a.headerlink"):
        a.decompose()
    return art


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def section_title(build: str, page: str, anchor: str) -> str:
    art = load(build, page)
    if art is None:
        return f"<missing page {page}>"
    if not anchor:
        h = art.find(re.compile("^h[1-6]$"))
        return "PAGE:" + (norm(h.get_text()) if h else "")
    el = art.find(attrs={"id": anchor})
    if el is None:
        return f"<missing id {anchor}>"
    sec = el if el.name == "section" else None
    if sec is None and el.parent is not None and el.parent.name == "section":
        # span label directly before the heading
        nxt = el.find_next_sibling()
        if nxt is not None and re.match("^h[1-6]$", nxt.name or ""):
            sec = el.parent
    if sec is None:
        if el.name in ("span",) and el.parent is not None:
            return f"{el.parent.name}:{norm(el.parent.get_text())[:80]}"
        return f"{el.name}:{norm(el.get_text())[:80]}"
    h = sec.find(re.compile("^h[1-6]$"))
    return "SEC:" + (norm(h.get_text()) if h else "?")


def links(build: str, page: str):
    art = load(build, page)
    out = []
    base = posixpath.dirname(page)
    for a in art.find_all("a", href=True):
        href = a["href"]
        text = norm(a.get_text())
        if re.match(r"^[a-z]+:", href):
            out.append((text, "EXT:" + href))
            continue
        path, _, anchor = href.partition("#")
        if path == "":
            target = page
        else:
            target = posixpath.normpath(posixpath.join(base, path))
        if target.endswith(".html"):
            out.append((text, target + " :: " + section_title(build, target, anchor)))
        else:
            out.append((text, "FILE:" + target + ("#" + anchor if anchor else "")))
    return out


def tables(art):
    res = []
    for t in art.find_all("table"):
        rows = []
        for tr in t.find_all("tr"):
            rows.append([norm(c.get_text()) for c in tr.find_all(["td", "th"], recursive=False)])
        res.append(rows)
    return res


def lists(art):
    res = []
    for l in art.find_all(["ol", "ul"]):
        if l.find_parent(["nav"]) is not None:
            continue
        items = l.find_all("li", recursive=False)
        res.append((l.name, l.get("start", "1") if l.name == "ol" else "", len(items),
                    [norm(i.get_text())[:60] for i in items]))
    return res


def code(art):
    return [p.get_text() for p in art.find_all("pre") if not p.find_parent(class_="mermaid")]


def mermaid(art):
    return [norm(m.get_text()) for m in art.find_all(class_="mermaid")]


def headings(art):
    return [(h.name, norm(h.get_text())) for h in art.find_all(re.compile("^h[1-6]$"))]


def emph(art):
    return [(e.name, norm(e.get_text())) for e in art.find_all(["strong", "em"])]


def text_tokens(art):
    clone = BeautifulSoup(str(art), "html.parser")
    for m in clone.find_all(class_="mermaid"):
        m.decompose()
    return clone.get_text(" ").split()


def seqdiff(a, b, ctx=6):
    out = []
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            continue
        out.append({
            "op": op,
            "old": " ".join(map(str, a[i1:i2]))[:600],
            "new": " ".join(map(str, b[j1:j2]))[:600],
            "ctx": " ".join(map(str, a[max(0, i1 - ctx):i1]))[-200:],
        })
    return out


def main():
    ob, nb, op, np_ = sys.argv[1:5]
    oa, na = load(ob, op), load(nb, np_)
    if oa is None or na is None:
        print(json.dumps({"error": f"missing {op if oa is None else np_}"}))
        return
    rep = {}
    rep["text"] = seqdiff(text_tokens(oa), text_tokens(na))
    ol, nl = links(ob, op), links(nb, np_)
    # links: compare after mapping old page names (.md built) to new (.rst built): same html names
    rep["links"] = seqdiff([f"{t} -> {d}" for t, d in ol], [f"{t} -> {d}" for t, d in nl], ctx=0)
    rep["nlinks"] = [len(ol), len(nl)]
    ot, nt = tables(oa), tables(na)
    rep["tables"] = {"count": [len(ot), len(nt)],
                     "diff": seqdiff([json.dumps(r, ensure_ascii=False) for t in ot for r in t],
                                     [json.dumps(r, ensure_ascii=False) for t in nt for r in t], ctx=0),
                     "shape_old": [(len(t), sorted({len(r) for r in t})) for t in ot],
                     "shape_new": [(len(t), sorted({len(r) for r in t})) for t in nt]}
    rep["lists"] = seqdiff([json.dumps(x, ensure_ascii=False) for x in lists(oa)],
                           [json.dumps(x, ensure_ascii=False) for x in lists(na)], ctx=0)
    rep["code"] = seqdiff(code(oa), code(na), ctx=0)
    rep["mermaid"] = seqdiff(mermaid(oa), mermaid(na), ctx=0)
    rep["nmermaid"] = [len(mermaid(oa)), len(mermaid(na))]
    rep["headings"] = seqdiff([f"{a}:{b}" for a, b in headings(oa)], [f"{a}:{b}" for a, b in headings(na)], ctx=0)
    rep["emph"] = seqdiff([f"{a}:{b}" for a, b in emph(oa)], [f"{a}:{b}" for a, b in emph(na)], ctx=0)
    print(json.dumps(rep, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
