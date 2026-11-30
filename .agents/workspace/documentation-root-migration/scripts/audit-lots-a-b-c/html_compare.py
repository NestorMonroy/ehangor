"""Compara el HTML construido de documentos antes (MyST) y después (RST).

Uso: html_compare.py OLD_BUILD NEW_BUILD OUT_JSON doc1 doc2 ...  (rutas sin extensión)
"""
import difflib
import json
import posixpath
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

from bs4 import BeautifulSoup, NavigableString

_cache: dict = {}


def soup_of(path: Path):
    if path not in _cache:
        _cache[path] = BeautifulSoup(path.read_text(encoding="utf-8"), "lxml") if path.exists() else None
    return _cache[path]


def article(s):
    a = s.find("article", attrs={"role": "main"})
    for h in a.select("a.headerlink"):
        h.decompose()
    return a


def norm(t: str) -> str:
    return re.sub(r"\s+", " ", t.replace("¶", "")).strip()


def words(a) -> list[str]:
    return norm(a.get_text(" ")).split(" ")


def tables(a):
    out = []
    for t in a.find_all("table"):
        rows = []
        for tr in t.find_all("tr"):
            rows.append([norm(c.get_text(" ")) for c in tr.find_all(["td", "th"], recursive=False)])
        out.append(rows)
    return out


def lists(a):
    out = []
    for l in a.find_all(["ol", "ul"]):
        items = l.find_all("li", recursive=False)
        out.append((l.name, l.get("start", "1") if l.name == "ol" else "", len(items),
                    norm(items[0].get_text(" "))[:40] if items else ""))
    return out


def codes(a):
    return [p.get_text() for p in a.find_all("pre")]


def mermaids(a):
    return [norm(m.get_text()) for m in a.select(".mermaid")]


def headings(a):
    return [(h.name, norm(h.get_text(" "))) for h in a.find_all(re.compile("^h[1-6]$"))]


def inline(a):
    out = []
    for t in a.find_all(["code", "strong", "em", "kbd"]):
        if t.find_parent("pre"):
            continue
        out.append((t.name, norm(t.get_text(" "))))
    return out


def strong_links(a):
    out = []
    for s in a.find_all(["strong", "em"]):
        if s.find("a"):
            out.append((s.name, norm(s.get_text(" "))))
    for x in a.find_all("a"):
        if x.find(["strong", "em"]):
            out.append(("a>" + x.find(["strong", "em"]).name, norm(x.get_text(" "))))
    return out


def target_descr(build: Path, page: Path, href: str):
    parts = urlsplit(href)
    if parts.scheme or href.startswith("mailto:"):
        return ("EXT", href)
    rel = unquote(parts.path)
    if rel:
        tgt = posixpath.normpath(posixpath.join(posixpath.dirname(page.relative_to(build).as_posix()), rel))
    else:
        tgt = page.relative_to(build).as_posix()
    frag = unquote(parts.fragment)
    tpath = build / tgt
    if not tgt.endswith(".html"):
        return ("FILE", tgt, frag)
    s = soup_of(tpath)
    if s is None:
        return ("MISSING", tgt, frag)
    if not frag:
        h = s.find("article", attrs={"role": "main"}).find(re.compile("^h[1-6]$"))
        return ("PAGE", tgt, norm(h.get_text(" ")) if h else "")
    el = s.find(id=frag)
    if el is None:
        return ("NOFRAG", tgt, frag)
    if el.name == "section":
        h = el.find(re.compile("^h[1-6]$"))
        return ("SEC", tgt, norm(h.get_text(" ")) if h else "")
    if el.name == "span" and el.parent is not None:
        # etiqueta RST antes de un elemento
        nxt = el.find_next_sibling()
        if nxt is not None and re.match("^h[1-6]$", nxt.name):
            return ("SEC", tgt, norm(nxt.get_text(" ")))
        if nxt is not None and nxt.name == "section":
            h = nxt.find(re.compile("^h[1-6]$"))
            return ("SEC", tgt, norm(h.get_text(" ")))
    return ("EL", tgt, el.name, norm(el.get_text(" "))[:60])


def links(build: Path, page: Path, a):
    out = []
    for x in a.find_all("a", href=True):
        if "headerlink" in (x.get("class") or []):
            continue
        out.append((norm(x.get_text(" ")), target_descr(build, page, x["href"])))
    return out


def word_diff(o, n, ctx=6):
    sm = difflib.SequenceMatcher(None, o, n, autojunk=False)
    res = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        res.append({
            "tag": tag,
            "old": " ".join(o[i1:i2])[:400],
            "new": " ".join(n[j1:j2])[:400],
            "ctx": " ".join(o[max(0, i1 - ctx):i1]) + " [...] " + " ".join(o[i2:i2 + ctx]),
        })
    return res


def multiset_diff(o, n):
    from collections import Counter
    co, cn = Counter(map(json.dumps, o)), Counter(map(json.dumps, n))
    return {"lost": [json.loads(k) for k in (co - cn).elements()],
            "added": [json.loads(k) for k in (cn - co).elements()]}


def main():
    old_b, new_b, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    report = {}
    for doc in sys.argv[4:]:
        op, np_ = old_b / f"{doc}.html", new_b / f"{doc}.html"
        so, sn = soup_of(op), soup_of(np_)
        if so is None or sn is None:
            report[doc] = {"error": f"missing old={so is None} new={sn is None}"}
            continue
        ao, an = article(so), article(sn)
        r = {}
        r["words"] = [len(words(ao)), len(words(an))]
        r["word_diff"] = word_diff(words(ao), words(an))
        to, tn = tables(ao), tables(an)
        r["tables"] = [len(to), len(tn)]
        r["table_diff"] = []
        for k, (x, y) in enumerate(zip(to, tn)):
            if x != y:
                r["table_diff"].append({"table": k, "old_rows": len(x), "new_rows": len(y),
                                        "cells_old": [len(rw) for rw in x], "cells_new": [len(rw) for rw in y],
                                        "first_diff": next(([i, a, b] for i, (a, b) in enumerate(zip(x, y)) if a != b), None)})
        lo, ln = lists(ao), lists(an)
        r["lists_equal"] = lo == ln
        if lo != ln:
            r["lists"] = multiset_diff(lo, ln)
        r["code_equal"] = codes(ao) == codes(an)
        if not r["code_equal"]:
            r["code"] = multiset_diff(codes(ao), codes(an))
        r["mermaid_equal"] = mermaids(ao) == mermaids(an)
        r["headings_equal"] = headings(ao) == headings(an)
        if not r["headings_equal"]:
            r["headings"] = multiset_diff(headings(ao), headings(an))
        r["inline"] = multiset_diff(inline(ao), inline(an))
        r["strong_links"] = multiset_diff(strong_links(ao), strong_links(an))
        lko, lkn = links(old_b, op, ao), links(new_b, np_, an)
        r["links"] = [len(lko), len(lkn)]
        r["links_diff"] = multiset_diff(lko, lkn)
        r["links_order_equal"] = lko == lkn
        report[doc] = r
    out.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")


main()
