"""Compara el HTML publicado (antes/después): texto visible y destinos de enlaces.

Uso: python compare_html.py HTML_BEFORE HTML_AFTER DOCLIST OUT_JSON
"""

import json
import os
import re
import sys
from difflib import SequenceMatcher
from pathlib import Path
from urllib.parse import unquote

from bs4 import BeautifulSoup

B1, B2, DOCLIST, OUT = sys.argv[1:5]
DOCS = [d.strip() for d in open(DOCLIST) if d.strip()]
CACHE = {}


def soup(root, page):
    key = (root, page)
    if key not in CACHE:
        p = Path(root) / page
        CACHE[key] = BeautifulSoup(p.read_text("utf-8"), "html.parser") if p.exists() else None
    return CACHE[key]


def article(s):
    return s.find("article", attrs={"role": "main"}) or s.find("article")


def norm(t):
    return re.sub(r"\s+", " ", t.replace(" ", " ")).strip()


def heading_for(root, page, frag):
    s = soup(root, page)
    if s is None:
        return "<missing page>"
    if not frag:
        return None
    el = s.find(id=frag)
    if el is None:
        return "<missing id:" + frag + ">"
    # la sección que contiene (o sigue a) el id
    if el.name == "section":
        sec = el
    elif el.name == "span" and not el.get_text(strip=True) and el.find_next_sibling() is not None and re.match(r"^h[1-6]$", el.find_next_sibling().name or ""):
        sec = el.find_parent("section")
    elif el.name == "span" and not el.get_text(strip=True):
        nxt = el.find_next_sibling()
        sec = nxt if nxt is not None and nxt.name == "section" else el.find_parent("section")
    else:
        sec = el.find_parent("section")
    if sec is None:
        return "<no section>"
    h = sec.find(re.compile(r"^h[1-6]$"))
    title = norm(h.get_text()).rstrip("#¶").strip()
    top = article(s).find("section")
    if sec is top:
        return None
    return title


def links(root, page):
    s = soup(root, page)
    art = article(s)
    out = []
    for a in art.find_all("a"):
        if "headerlink" in (a.get("class") or []):
            continue
        href = a.get("href")
        if href is None:
            continue
        text = norm(a.get_text())
        if re.match(r"^[a-z]+:", href):
            out.append((text, "url", href, None))
            continue
        path, _, frag = href.partition("#")
        frag = unquote(frag)
        target = os.path.normpath(os.path.join(os.path.dirname(page), path)) if path else page
        if "_downloads" in target or "_images" in target:
            out.append((text, "download", os.path.basename(target), None))
            continue
        out.append((text, "page", target, heading_for(root, target, frag)))
    return out


def visible_text(root, page):
    art = article(soup(root, page))
    art = BeautifulSoup(str(art), "html.parser")
    for a in art.select("a.headerlink"):
        a.decompose()
    blocks = []
    for el in art.find_all(["h1", "h2", "h3", "h4", "h5", "h6", "p", "pre", "th", "td", "dt", "li"]):
        if el.name == "li" and el.find("p"):
            continue
        if el.name in ("td", "th") and el.find("p"):
            # celda con párrafos: se toman sus p
            continue
        blocks.append((el.name if el.name not in ("th", "td") else "cell", norm(el.get_text())))
    return blocks


def classes(root, page):
    art = article(soup(root, page))
    from collections import Counter

    c = Counter()
    for el in art.find_all(True):
        c[el.name] += 1
    return dict(c)


report = {}
for d in DOCS:
    page = d + ".html"
    l1, l2 = links(B1, page), links(B2, page)
    t1, t2 = visible_text(B1, page), visible_text(B2, page)
    r = {}
    r["link_count"] = [len(l1), len(l2)]
    r["link_diffs"] = [
        {"op": op, "before": l1[a:b], "after": l2[c:e]}
        for op, a, b, c, e in SequenceMatcher(None, l1, l2, autojunk=False).get_opcodes()
        if op != "equal"
    ]
    r["broken"] = [x for x in l2 if x[3] and x[3].startswith("<")] + [x for x in l1 if x[3] and x[3].startswith("<")]
    r["text_diffs"] = [
        {"op": op, "before": t1[a:b], "after": t2[c:e]}
        for op, a, b, c, e in SequenceMatcher(None, t1, t2, autojunk=False).get_opcodes()
        if op != "equal"
    ]
    r["text_count"] = [len(t1), len(t2)]
    c1, c2 = classes(B1, page), classes(B2, page)
    r["tags"] = {k: [c1.get(k, 0), c2.get(k, 0)] for k in sorted(set(c1) | set(c2)) if c1.get(k, 0) != c2.get(k, 0)}
    report[d] = r
Path(OUT).write_text(json.dumps(report, ensure_ascii=False, indent=1), "utf-8")
tot_l = sum(r["link_count"][1] for r in report.values())
print("links", tot_l)
for d, r in report.items():
    f = {k: len(r[k]) for k in ("link_diffs", "broken", "text_diffs") if r[k]}
    if f:
        print(d, f)
