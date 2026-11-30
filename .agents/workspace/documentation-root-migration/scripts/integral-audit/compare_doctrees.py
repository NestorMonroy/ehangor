"""Compara los doctrees publicados: construcción anterior (MyST) frente a posterior (RST).

Uso: python compare_doctrees.py BUILD_BEFORE BUILD_AFTER DOCLIST OUT_JSON
"""

import json
import os
import pickle
import re
import sys
from collections import Counter
from difflib import SequenceMatcher
from pathlib import Path

from docutils import nodes

sys.setrecursionlimit(10000)
B1, B2, DOCLIST, OUT = sys.argv[1:5]
DOCS = [d.strip() for d in open(DOCLIST) if d.strip()]


def norm(t):
    return re.sub(r"\s+", " ", t.replace(" ", " ")).strip()


class Build:
    def __init__(self, path):
        self.path = Path(path)
        self.env = pickle.load(open(self.path / ".doctrees" / "environment.pickle", "rb"))
        self.labels = self.env.domaindata["std"]["labels"]
        self.anon = self.env.domaindata["std"]["anonlabels"]
        self.cache = {}

    def tree(self, d):
        if d not in self.cache:
            self.cache[d] = pickle.load(open(self.path / ".doctrees" / f"{d}.doctree", "rb"))
        return self.cache[d]

    def section_of_id(self, d, ident):
        tree = self.tree(d)
        for sec in tree.findall(nodes.section):
            if ident in sec["ids"]:
                top = next(iter(tree.findall(nodes.section)))
                if sec is top:
                    return None
                return norm(sec.next_node(nodes.title).astext())
        # destino no-sección (target inline, etc.)
        for n in tree.findall(nodes.Element):
            if ident in n.get("ids", []):
                return "<id:" + n.tagname + ">"
        return "<missing:" + ident + ">"

    def resolve(self, x, d):
        t = x.tagname
        if t == "pending_xref":
            rtype, target = x.get("reftype"), x.get("reftarget", "")
            dom = x.get("refdomain")
            if rtype == "doc":
                tgt = target[1:] if target.startswith("/") else os.path.normpath(os.path.join(os.path.dirname(d), target))
                return ("doc", tgt, None)
            if rtype in ("ref", "myst"):
                if rtype == "myst":
                    # MyST: refdoc + reftarget (ruta o ancla)
                    path, _, frag = target.partition("#")
                    if path:
                        base = os.path.normpath(os.path.join(os.path.dirname(d), path))
                        base = os.path.splitext(base)[0]
                    else:
                        base = d
                    if not frag:
                        if base in self.env.all_docs:
                            return ("doc", base, None)
                        lab = path.lower()
                        if lab in self.labels:
                            dd, lid, _ = self.labels[lab]
                            return ("doc", dd, self.section_of_id(dd, lid))
                        return ("unresolved-myst", target, None)
                    # ancla de encabezado del documento destino o etiqueta
                    sl = self.env.metadata.get(base, {})
                    anchors = getattr(self.env, "myst_anchors", None)
                    lab = frag.lower()
                    # buscar id en el doctree destino
                    if base in self.env.all_docs:
                        tree = self.tree(base)
                        for sec in tree.findall(nodes.section):
                            if frag in sec["ids"] or ("slug" in sec and sec["slug"] == frag):
                                return ("doc", base, self.section_of_id(base, sec["ids"][0]))
                        for sec in tree.findall(nodes.section):
                            if sec.get("slug") == frag:
                                return ("doc", base, self.section_of_id(base, sec["ids"][0]))
                    if lab in self.labels:
                        dd, lid, _ = self.labels[lab]
                        return ("doc", dd, self.section_of_id(dd, lid))
                    return ("unresolved-myst", target, None)
                lab = target.lower()
                if lab in self.labels:
                    dd, lid, _ = self.labels[lab]
                    return ("doc", dd, self.section_of_id(dd, lid))
                return ("unresolved", target, None)
            return ("other", f"{dom}:{rtype}:{target}", None)
        if t == "download_reference":
            return ("download", os.path.normpath(os.path.join(os.path.dirname(d), x.get("reftarget"))), None)
        if t == "reference":
            if "refuri" in x:
                uri = x["refuri"]
                if re.match(r"^[a-z]+:", uri):
                    return ("url", uri, None)
                return ("relative-uri", uri, None)
            if "refid" in x:
                return ("doc", d, self.section_of_id(d, x["refid"]))
        return ("?", t, None)


def inline_sig(node):
    """Secuencia de realces dentro de un bloque: (etiqueta, texto, anidamiento)."""
    out = []
    for n in node.findall(nodes.Inline):
        if n.tagname in ("strong", "emphasis", "literal"):
            anc = []
            p = n.parent
            while p is not None and p is not node:
                if p.tagname in ("strong", "emphasis", "literal", "reference", "pending_xref"):
                    anc.append(p.tagname)
                p = p.parent
            out.append((n.tagname, norm(n.astext()), "/".join(reversed(anc))))
    return out


def units(build, d):
    tree = build.tree(d)
    res = []
    links = []

    def lk(node):
        for x in node.findall(lambda n: n.tagname in ("pending_xref", "reference", "download_reference")):
            if x.tagname == "reference" and x.parent is not None and x.parent.tagname in ("pending_xref", "download_reference"):
                continue
            if x.tagname == "reference" and x.get("internal") and "refuri" in x and x.parent is not None and x.parent.tagname == "pending_xref":
                continue
            links.append((norm(x.astext()),) + build.resolve(x, d))

    def add(kind, node, text=None, **kw):
        res.append({"kind": kind, "text": norm(node.astext()) if text is None else text, "inline": inline_sig(node) if node is not None else [], **kw})

    def walk(node, depth=0, ld=0):
        for c in node.children:
            t = c.tagname
            if t == "section":
                title = c.next_node(nodes.title)
                lk(title)
                add("heading", title, level=depth + 1)
                walk(c, depth + 1, ld)
            elif t in ("title", "target"):
                continue
            elif t == "paragraph":
                lk(c)
                add("para", c)
            elif t in ("bullet_list", "enumerated_list"):
                start = c.get("start", 1)
                for k, item in enumerate(c.children):
                    first = item.children[0] if item.children and item.children[0].tagname == "paragraph" else None
                    if first is not None:
                        lk(first)
                    add("item", first, text=norm(first.astext()) if first is not None else "", depth=ld,
                        number=start + k if t == "enumerated_list" else None)
                    h = nodes.Element()
                    h.children = item.children[1:] if first is not None else item.children
                    walk(h, depth, ld + 1)
            elif t == "field_list":
                for f in c.children:
                    body = f[1]
                    fp = body.children[0] if body.children and body.children[0].tagname == "paragraph" else None
                    lk(f[0])
                    if fp is not None:
                        lk(fp)
                    sig = inline_sig(f[0]) + (inline_sig(fp) if fp is not None else [])
                    res.append({"kind": "item", "text": norm(f[0].astext() + ": " + (fp.astext() if fp is not None else "")), "inline": sig, "field": True, "depth": ld, "number": None})
                    h = nodes.Element()
                    h.children = body.children[1:] if fp is not None else body.children
                    walk(h, depth, ld + 1)
            elif t == "table":
                ncols = None
                for g in c.findall(nodes.tgroup):
                    ncols = g["cols"]
                head = sum(len(th.children) for th in c.findall(nodes.thead))
                rows = []
                for row in c.findall(nodes.row):
                    cells = []
                    for e in row.children:
                        lk(e)
                        cells.append(norm(" ".join(p.astext() for p in e.children)))
                    rows.append(cells)
                    res.append({"kind": "row", "text": " | ".join(cells), "inline": inline_sig(row)})
                res.append({"kind": "table-shape", "text": f"cols={ncols} head={head} rows={len(rows)}", "inline": []})
            elif t == "literal_block":
                res.append({"kind": "code", "text": c.astext().strip("\n"), "inline": [], "lang": c.get("language")})
            elif t == "mermaid":
                res.append({"kind": "code", "text": c["code"].strip("\n"), "inline": [], "lang": "mermaid"})
            elif t == "comment":
                res.append({"kind": "comment", "text": c.astext(), "inline": []})
            elif t == "transition":
                res.append({"kind": "transition", "text": "", "inline": []})
            elif t == "compound" and "toctree-wrapper" in c.get("classes", []):
                tt = c.next_node(lambda n: n.tagname == "toctree")
                res.append({"kind": "toctree", "text": json.dumps({"entries": [e for _, e in tt["entries"]], "glob": tt.get("glob"), "hidden": tt.get("hidden"), "maxdepth": tt.get("maxdepth"), "caption": tt.get("caption"), "numbered": tt.get("numbered"), "titlesonly": tt.get("titlesonly")}), "inline": []})
            elif t in ("block_quote", "container", "compound"):
                walk(c, depth, ld)
            else:
                lk(c)
                res.append({"kind": "other:" + t, "text": norm(c.astext()), "inline": inline_sig(c)})

    walk(tree)
    return res, links


b1, b2 = Build(B1), Build(B2)
report = {}
tot = Counter()
for d in DOCS:
    u1, l1 = units(b1, d)
    u2, l2 = units(b2, d)
    r = {}
    k1 = [(u["kind"], u["text"]) for u in u1 if u["kind"] != "comment"]
    k2 = [(u["kind"], u["text"]) for u in u2 if u["kind"] != "comment"]
    tot["units"] += len(k2)
    sm = SequenceMatcher(None, k1, k2, autojunk=False)
    r["text"] = [{"op": op, "before": k1[a:b], "after": k2[c_:e]} for op, a, b, c_, e in sm.get_opcodes() if op != "equal"]
    # realces por bloque (solo bloques cuyo texto coincide)
    inl = []
    v1 = [u for u in u1 if u["kind"] != "comment"]
    v2 = [u for u in u2 if u["kind"] != "comment"]
    for op, a, b, c_, e in sm.get_opcodes():
        if op == "equal":
            for x, y in zip(v1[a:b], v2[c_:e]):
                if x["inline"] != y["inline"]:
                    inl.append({"block": x["text"][:160], "before": x["inline"], "after": y["inline"]})
    r["inline"] = inl
    # forma: profundidad de listas / numeración / campos
    shape = []
    for op, a, b, c_, e in sm.get_opcodes():
        if op == "equal":
            for x, y in zip(v1[a:b], v2[c_:e]):
                for key in ("depth", "number", "level", "lang"):
                    if x.get(key) != y.get(key):
                        shape.append({"block": x["text"][:120], "key": key, "before": x.get(key), "after": y.get(key)})
    r["shape"] = shape
    r["links"] = [{"op": op, "before": l1[a:b], "after": l2[c_:e]} for op, a, b, c_, e in SequenceMatcher(None, l1, l2, autojunk=False).get_opcodes() if op != "equal"]
    tot["links"] += len(l2)
    r["comments_before"] = [u["text"] for u in u1 if u["kind"] == "comment"]
    r["comments_after"] = [u["text"] for u in u2 if u["kind"] == "comment"]
    r["unresolved"] = [x for x in l1 + l2 if x[1] not in ("doc", "url", "download")]
    tot["inline_diff_blocks"] += len(inl)
    report[d] = r
report["_totals"] = dict(tot)
Path(OUT).write_text(json.dumps(report, ensure_ascii=False, indent=1), "utf-8")
print(dict(tot))
for d in DOCS:
    r = report[d]
    f = {k: len(r[k]) for k in ("text", "inline", "shape", "links", "unresolved") if r[k]}
    if f:
        print(d, f)
