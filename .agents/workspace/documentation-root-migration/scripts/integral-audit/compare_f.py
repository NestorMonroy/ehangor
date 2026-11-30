"""Comparación independiente Markdown (5ec0b9e^) frente a RST (doctree de Sphinx).

No usa los lectores del repositorio. Markdown: analizador propio por líneas y
expresiones regulares. RST: doctrees que Sphinx guardó en la construcción
(`.doctrees/*.doctree`) y el entorno (`environment.pickle`) para resolver
etiquetas.

Uso: python compare_f.py BEFORE_ROOT AFTER_ROOT BUILD_DIR OUT_JSON
"""

import json
import os
import pickle
import re
import sys
import unicodedata
from collections import Counter
from difflib import SequenceMatcher
from pathlib import Path

from docutils import nodes

BEFORE, AFTER, BUILD, OUT = (Path(a) for a in sys.argv[1:5])
DOC = "doc"

# --------------------------------------------------------------------------
# Normalización común
# --------------------------------------------------------------------------


def norm(text: str) -> str:
    text = unicodedata.normalize("NFC", text).replace(" ", " ")
    return re.sub(r"\s+", " ", text).strip()


ID_RE = re.compile(
    r"(?<![\w-])("
    r"UC-\d{2}|BReq-\d+|BR-\d+|FR-\d+\.\d+|SUP-[A-Z]+\d+|RNF-?\d+|DN-\d+|ADR-\d{4}"
    r"|D-\d+|D-0\d|R-\d+|H-?\d+|I1\d\d|AC-?\d+|T\d+(?:-[A-Z]+\d+)?|[AE]\d+|P\d+|C\d+"
    r")(?![\w])"
)
STATE_RE = re.compile(r"\[estado: [^\]]*\]")

# --------------------------------------------------------------------------
# Markdown: analizador propio
# --------------------------------------------------------------------------

LINK_RE = re.compile(r"(!?)\[((?:[^\[\]]|\[[^\]]*\])*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
AUTOLINK_RE = re.compile(r"<(https?://[^>]+)>")


def md_inline(text: str, links: list | None = None) -> str:
    """Texto plano de una línea Markdown; registra los enlaces."""
    codes: list[str] = []

    def keep_code(m):
        codes.append(m.group(2))
        return f"\x00{len(codes) - 1}\x00"

    text = re.sub(r"(`+)(.+?)\1", lambda m: keep_code(m) if True else "", text)
    # código: el contenido de `x` se conserva literal (sin recortar).

    def link(m):
        label = m.group(2)
        plain = md_inline_simple(label, codes)
        if links is not None:
            links.append({"text": norm(plain), "url": m.group(3), "image": bool(m.group(1))})
        return plain

    text = LINK_RE.sub(link, text)

    def auto(m):
        if links is not None:
            links.append({"text": m.group(1), "url": m.group(1), "image": False})
        return m.group(1)

    text = AUTOLINK_RE.sub(auto, text)
    return md_inline_simple(text, codes)


def md_inline_simple(text: str, codes: list[str]) -> str:
    text = re.sub(r"\\([\\`*_{}\[\]()#+\-.!|<>])", lambda m: "\x01" + str(ord(m.group(1))) + "\x01", text)
    text = re.sub(r"\*\*|__", "", text)
    text = re.sub(r"(?<![\w*])\*(?=\S)(.+?)(?<=\S)\*(?![\w*])", r"\1", text)
    text = re.sub(r"(?<![\w])_(?=\S)(.+?)(?<=\S)_(?![\w])", r"\1", text)
    text = re.sub(r"\x01(\d+)\x01", lambda m: chr(int(m.group(1))), text)
    text = re.sub(r"\x00(\d+)\x00", lambda m: codes[int(m.group(1))], text)
    text = text.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")
    return text


def split_row(line: str) -> list[str]:
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|") and not line.endswith("\\|"):
        line = line[:-1]
    cells, cur, in_code, i = [], "", False, 0
    while i < len(line):
        ch = line[i]
        if ch == "\\" and i + 1 < len(line) and line[i + 1] == "|":
            cur += "\\|"
            i += 2
            continue
        if ch == "`":
            in_code = not in_code
        if ch == "|" and not in_code:
            cells.append(cur)
            cur = ""
        else:
            cur += ch
        i += 1
    cells.append(cur)
    return [c.strip() for c in cells]


ITEM_RE = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$")
HEAD_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
SEP_RE = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?\s*$")


def parse_md(path: Path) -> dict:
    lines = path.read_text("utf-8").splitlines()
    units: list[dict] = []
    links: list[dict] = []
    headings: list[str] = []
    myst_labels: dict[str, int] = {}
    i = 0
    n = len(lines)

    def add(kind, text, **extra):
        units.append({"kind": kind, "text": text, **extra})

    while i < n:
        line = lines[i]
        s = line.strip()
        if not s:
            i += 1
            continue
        m = re.match(r"^(\s*)(`{3,})(.*)$", line)
        if m:
            fence, info, indent = m.group(2), m.group(3).strip(), len(m.group(1))
            body = []
            i += 1
            while i < n and not lines[i].strip().startswith(fence):
                body.append(lines[i][indent:] if lines[i][:indent].strip() == "" else lines[i])
                i += 1
            i += 1
            if info.startswith("{toctree}"):
                opts = [b.strip() for b in body if b.strip().startswith(":")]
                entries = [b.strip() for b in body if b.strip() and not b.strip().startswith(":")]
                add("toctree", "", entries=entries, options=sorted(opts))
            else:
                add("code", "\n".join(body).strip("\n"), lang=info)
            continue
        m = re.match(r"^<!--\s*(.*?)\s*-->$", s)
        if m:
            add("marker", m.group(1))
            i += 1
            continue
        m = re.match(r"^\(([^)]+)\)=$", s)
        if m:
            myst_labels[m.group(1)] = len(headings)  # índice del siguiente encabezado
            i += 1
            continue
        m = HEAD_RE.match(line)
        if m:
            text = norm(md_inline(m.group(2), links))
            headings.append(text)
            add("heading", text, level=len(m.group(1)))
            i += 1
            continue
        if re.match(r"^(-{3,}|\*{3,})$", s):
            add("transition", "")
            i += 1
            continue
        if s.startswith("|"):
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                if not SEP_RE.match(lines[i]):
                    rows.append([norm(md_inline(c, links)) for c in split_row(lines[i])])
                i += 1
            add("table", "", rows=rows)
            for r in rows:
                add("row", " | ".join(r), cells=r)
            continue
        m = ITEM_RE.match(line)
        if m:
            indent = len(m.group(1))
            marker = m.group(2)
            text_lines = [m.group(3)]
            i += 1
            while i < n:
                nxt = lines[i]
                if not nxt.strip():
                    break
                if ITEM_RE.match(nxt) or nxt.strip().startswith("|") or nxt.strip().startswith("```"):
                    break
                text_lines.append(nxt.strip())
                i += 1
            number = int(marker[:-1]) if marker[0].isdigit() else None
            add(
                "item",
                norm(md_inline(" ".join(text_lines), links)),
                depth=indent,
                number=number,
                bullet=number is None,
            )
            continue
        # párrafo
        para = [s]
        i += 1
        while i < n and lines[i].strip() and not (
            ITEM_RE.match(lines[i])
            or HEAD_RE.match(lines[i])
            or lines[i].strip().startswith("|")
            or lines[i].strip().startswith("```")
        ):
            para.append(lines[i].strip())
            i += 1
        add("para", norm(md_inline(" ".join(para), links)))
    return {"units": units, "links": links, "headings": headings, "myst_labels": myst_labels}


def github_slugs(headings: list[str]) -> dict[str, str]:
    """Ancla de GitHub (implementación propia) -> título."""
    seen: Counter = Counter()
    out = {}
    for h in headings:
        slug = h.lower()
        slug = "".join(ch for ch in slug if ch.isalnum() or ch in " -_")
        slug = slug.replace(" ", "-")
        k = slug if seen[slug] == 0 else f"{slug}-{seen[slug]}"
        seen[slug] += 1
        out[k] = h
    return out


# --------------------------------------------------------------------------
# RST: doctree de Sphinx
# --------------------------------------------------------------------------

sys.setrecursionlimit(10000)
ENV = pickle.load(open(BUILD / ".doctrees" / "environment.pickle", "rb"))
STD_LABELS = ENV.domaindata["std"]["labels"]  # label -> (docname, labelid, sectname)
STD_ANON = ENV.domaindata["std"]["anonlabels"]
TITLES = {d: norm(t.astext()) for d, t in ENV.titles.items()}


def load_doctree(docname: str):
    return pickle.load(open(BUILD / ".doctrees" / f"{docname}.doctree", "rb"))


def rst_text(node) -> str:
    return norm(node.astext())


def first_para_text(item) -> str:
    for c in item.children:
        if isinstance(c, nodes.paragraph):
            return rst_text(c)
    return ""


def resolve_rst_xref(node, docname):
    rtype = node.get("reftype")
    target = node.get("reftarget", "")
    if rtype == "doc":
        if target.startswith("/"):
            d = target[1:]
        else:
            d = os.path.normpath(os.path.join(os.path.dirname(docname), target)).replace("\\", "/")
        return {"doc": d, "section": None}
    if rtype in ("ref", "numref"):
        lab = target.lower()
        if lab in STD_LABELS:
            d, lid, sect = STD_LABELS[lab]
            # etiqueta de documento si su sección es el título del documento
            is_doc = norm(sect) == TITLES.get(d)
            # distinguir: ¿la etiqueta precede a la sección raíz?
            tree = load_doctree(d)
            top = next(iter(tree.findall(nodes.section)), None)
            if top is not None and lid in top["ids"]:
                return {"doc": d, "section": None}
            return {"doc": d, "section": norm(sect)}
        return {"doc": None, "section": None, "unresolved": target}
    return {"doc": None, "section": None, "other": f"{rtype}:{target}"}


def parse_rst(docname: str) -> dict:
    tree = load_doctree(docname)
    units: list[dict] = []
    links: list[dict] = []

    def add(kind, text, **extra):
        units.append({"kind": kind, "text": text, **extra})

    def inline_links(node):
        for x in node.findall(lambda n: isinstance(n, (nodes.reference, nodes.Element)) and n.tagname in ("pending_xref", "reference", "download_reference")):
            if x.tagname == "pending_xref":
                links.append({"text": rst_text(x), **resolve_rst_xref(x, docname)})
            elif x.tagname == "download_reference":
                links.append({"text": rst_text(x), "download": x.get("reftarget")})
            elif x.tagname == "reference":
                if x.parent is not None and x.parent.tagname == "pending_xref":
                    continue
                if "refuri" in x:
                    links.append({"text": rst_text(x), "url": x["refuri"]})
                elif "refid" in x:
                    links.append({"text": rst_text(x), "refid": x["refid"]})

    def walk(node, depth=0, list_depth=0):
        for c in node.children:
            t = c.tagname
            if t == "section":
                title = c.next_node(nodes.title)
                inline_links(title)
                add("heading", rst_text(title), level=depth + 1)
                walk(c, depth + 1, list_depth)
            elif t == "title":
                continue
            elif t == "paragraph":
                inline_links(c)
                add("para", rst_text(c))
            elif t in ("bullet_list", "enumerated_list"):
                start = c.get("start", 1)
                for k, item in enumerate(c.children):
                    first = None
                    rest = []
                    for cc in item.children:
                        if first is None and isinstance(cc, nodes.paragraph):
                            first = cc
                        else:
                            rest.append(cc)
                    if first is not None:
                        inline_links(first)
                    add(
                        "item",
                        rst_text(first) if first is not None else "",
                        depth=list_depth,
                        number=(start + k) if t == "enumerated_list" else None,
                        bullet=t == "bullet_list",
                    )
                    holder = nodes.Element()
                    holder.children = rest
                    walk(holder, depth, list_depth + 1)
            elif t == "field_list":
                for f in c.children:
                    name = rst_text(f[0])
                    body = f[1]
                    inline_links(f[0])
                    if body.children and isinstance(body.children[0], nodes.paragraph):
                        inline_links(body.children[0])
                    fpara = body.children[0] if body.children and isinstance(body.children[0], nodes.paragraph) else None
                    add("field", norm(name + ": " + (fpara.astext() if fpara is not None else "")), name=name)
                    holder = nodes.Element()
                    holder.children = body.children[1:] if fpara is not None else body.children
                    walk(holder, depth, list_depth + 1)
            elif t == "table":
                rows = []
                for row in c.findall(nodes.row):
                    cells = []
                    for entry in row.children:
                        inline_links(entry)
                        cells.append(norm(" ".join(p.astext() for p in entry.children)))
                    rows.append(cells)
                add("table", "", rows=rows)
                for r in rows:
                    add("row", " | ".join(r), cells=r)
            elif t == "literal_block":
                add("code", c.astext().strip("\n"), lang=c.get("language", ""))
            elif t == "mermaid":
                add("code", c["code"].strip("\n"), lang="mermaid")
            elif t == "comment":
                add("marker", c.astext())
            elif t == "transition":
                add("transition", "")
            elif t == "compound" and "toctree-wrapper" in c.get("classes", []):
                tt = c.next_node(lambda n: n.tagname == "toctree")
                add("toctree", "", entries=[e for _, e in tt["entries"]], glob=tt.get("glob"), hidden=tt.get("hidden"), maxdepth=tt.get("maxdepth"), rawentries=tt.get("rawentries"), includefiles=tt.get("includefiles"))
            elif t == "target":
                continue
            elif t in ("block_quote", "container", "compound", "definition_list"):
                walk(c, depth, list_depth)
            else:
                inline_links(c)
                add("other:" + t, rst_text(c))

    walk(tree)
    return {"units": units, "links": links}


# --------------------------------------------------------------------------
# Resolución de enlaces Markdown (en el árbol anterior)
# --------------------------------------------------------------------------

RST_LABEL_RE = re.compile(r"^\.\. _([^:]+):\s*$")


def rst_labels_before(path: Path) -> dict[str, str | None]:
    """Etiqueta -> título siguiente (None si es la del documento)."""
    lines = path.read_text("utf-8").splitlines()
    out = {}
    first_title_seen = False
    pending = []
    for k, line in enumerate(lines):
        m = RST_LABEL_RE.match(line)
        if m:
            pending.append(m.group(1))
            continue
        if not line.strip():
            continue
        # ¿título? (línea seguida de subrayado, o sobre/sub-rayado)
        nxt = lines[k + 1] if k + 1 < len(lines) else ""
        is_over = re.match(r"^([=\-~^\"'`#*+])\1{2,}$", line) and k + 2 < len(lines) and re.match(r"^([=\-~^\"'`#*+])\1{2,}$", lines[k + 2])
        if is_over:
            continue
        if re.match(r"^([=\-~^\"'`#*+])\1{2,}$", nxt) and len(nxt) >= len(line.strip()) - 2:
            title = norm(re.sub(r"[*`]", "", line))
            for p in pending:
                out[p] = None if not first_title_seen else title
            pending = []
            first_title_seen = True
            continue
        if pending:
            for p in pending:
                out[p] = "<non-title>"
            pending = []
    return out


MD_DOCS: dict[str, dict] = {}
RST_BEFORE_LABELS: dict[str, dict] = {}
GLOBAL_LABELS: dict[str, tuple[str, str | None]] = {}

for p in (BEFORE / DOC).rglob("*.rst"):
    d = p.relative_to(BEFORE / DOC).with_suffix("").as_posix()
    labs = rst_labels_before(p)
    RST_BEFORE_LABELS[d] = labs
    for lab, title in labs.items():
        GLOBAL_LABELS[lab] = (d, title)


def md_doc(d: str):
    if d not in MD_DOCS:
        p = BEFORE / DOC / f"{d}.md"
        MD_DOCS[d] = parse_md(p) if p.exists() else None
    return MD_DOCS[d]


for p in (BEFORE / DOC).rglob("*.md"):
    d = p.relative_to(BEFORE / DOC).with_suffix("").as_posix()
    info = md_doc(d)
    for lab, idx in info["myst_labels"].items():
        GLOBAL_LABELS[lab] = (d, info["headings"][idx] if idx < len(info["headings"]) and idx > 0 else (None if idx == 0 else "?"))


def resolve_md_link(url: str, docname: str):
    if re.match(r"^[a-z]+:", url):
        return {"url": url}
    path, _, frag = url.partition("#")
    if path:
        full = os.path.normpath(os.path.join(os.path.dirname(docname), path)).replace("\\", "/")
        base, ext = os.path.splitext(full)
        if ext not in (".md", ".rst"):
            return {"download": full}
        d = base
    else:
        d = docname
    if not frag:
        return {"doc": d, "section": None}
    info = md_doc(d)
    if info is not None:
        slugs = github_slugs(info["headings"])
        if frag in slugs:
            title = slugs[frag]
            return {"doc": d, "section": None if title == info["headings"][0] else title}
        if frag in info["myst_labels"]:
            idx = info["myst_labels"][frag]
            return {"doc": d, "section": info["headings"][idx] if idx else None}
    if d in RST_BEFORE_LABELS and frag in RST_BEFORE_LABELS[d]:
        return {"doc": d, "section": RST_BEFORE_LABELS[d][frag]}
    if not path and frag in GLOBAL_LABELS:  # MyST: #etiqueta global
        gd, title = GLOBAL_LABELS[frag]
        return {"doc": gd, "section": title}
    return {"doc": d, "section": None, "unresolved": frag}


# --------------------------------------------------------------------------
# Comparación por documento
# --------------------------------------------------------------------------


def unsmart(t):
    return t.replace("«", '"').replace("»", '"').replace("“", '"').replace("”", '"').replace("’", "'").replace("‘", "'").replace("…", "...").replace("—", "---").replace("–", "--")


def comparable(units):
    out = []
    for u in units:
        if u["kind"] in ("table",):
            continue
        k = u["kind"]
        if k == "field":
            k = "item"  # campos de cabecera: «- **Campo:** valor» en Markdown
        out.append((k, unsmart(u["text"])))
    return out


def ids_of(units):
    c = Counter()
    for u in units:
        c.update(ID_RE.findall(u["text"]))
    return c


def states_of(units):
    out = []
    for u in units:
        for s in STATE_RE.findall(u["text"]):
            flow = re.match(r"^([AE]\d+)\.", u["text"])
            out.append((flow.group(1) if flow else u["text"][:40], s))
    return out


def main():
    docs = sorted(
        p.relative_to(AFTER / DOC).with_suffix("").as_posix()
        for p in list((AFTER / DOC / "requirements").rglob("*.rst")) + [AFTER / DOC / "index.rst"]
    )
    report = {}
    totals = Counter()
    for d in docs:
        md = md_doc(d)
        rst = parse_rst(d)
        r: dict = {}
        a, b = comparable(md["units"]), comparable(rst["units"])
        totals["md_units"] += len(a)
        totals["rst_units"] += len(b)
        sm = SequenceMatcher(None, a, b, autojunk=False)
        diffs = []
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op != "equal":
                diffs.append({"op": op, "md": a[i1:i2], "rst": b[j1:j2]})
        r["unit_diffs"] = diffs
        # tablas: filas y celdas
        mt = [u["rows"] for u in md["units"] if u["kind"] == "table"]
        rt = [u["rows"] for u in rst["units"] if u["kind"] == "table"]
        totals["tables"] += len(rt)
        totals["rows"] += sum(len(t) for t in rt)
        totals["cells"] += sum(len(row) for t in rt for row in t)
        mt = [[[unsmart(c) for c in row] for row in t] for t in mt]
        rt = [[[unsmart(c) for c in row] for row in t] for t in rt]
        r["tables"] = {"md": len(mt), "rst": len(rt), "equal": mt == rt}
        if mt != rt:
            r["table_diffs"] = [
                {"index": k, "md": x, "rst": y} for k, (x, y) in enumerate(zip(mt, rt)) if x != y
            ]
        # identificadores
        im, ir = ids_of(md["units"]), ids_of(rst["units"])
        totals["id_occurrences"] += sum(ir.values())
        if im != ir:
            r["id_diffs"] = {"only_md": dict(im - ir), "only_rst": dict(ir - im)}
        # estados
        sm_, sr_ = states_of(md["units"]), states_of(rst["units"])
        totals["state_marks"] += len(sr_)
        if sm_ != sr_:
            r["state_diffs"] = {"md": sm_, "rst": sr_}
        # código / mermaid
        cm = [(u["lang"], u["text"]) for u in md["units"] if u["kind"] == "code"]
        cr = [(u["lang"], u["text"]) for u in rst["units"] if u["kind"] == "code"]
        totals["code_blocks"] += len(cr)
        if cm != cr:
            r["code_diffs"] = {"md": cm, "rst": cr}
        # toctree
        tm = [u for u in md["units"] if u["kind"] == "toctree"]
        tr = [u for u in rst["units"] if u["kind"] == "toctree"]
        if tm or tr:
            r["toctree"] = {"md": tm, "rst": tr}
        # marcadores
        mm = [u["text"] for u in md["units"] if u["kind"] == "marker"]
        mr = [u["text"] for u in rst["units"] if u["kind"] == "marker"]
        if mm or mr:
            r["markers"] = {"md": mm, "rst": mr}
        # enlaces
        lm = []
        for L in md["links"]:
            lm.append({"text": L["text"], **resolve_md_link(L["url"], d), "raw": L["url"]})
        lr = rst["links"]
        totals["links_md"] += len(lm)
        totals["links_rst"] += len(lr)

        def key(L):
            return (L["text"], L.get("doc"), L.get("section"), L.get("url"), L.get("download"))

        km, kr = [key(x) for x in lm], [key(x) for x in lr]
        if km != kr:
            sm2 = SequenceMatcher(None, km, kr, autojunk=False)
            r["link_diffs"] = [
                {"op": op, "md": [lm[k] for k in range(i1, i2)], "rst": [lr[k] for k in range(j1, j2)]}
                for op, i1, i2, j1, j2 in sm2.get_opcodes()
                if op != "equal"
            ]
        unresolved = [x for x in lm if x.get("unresolved")] + [x for x in lr if x.get("unresolved") or x.get("other")]
        if unresolved:
            r["unresolved"] = unresolved
        r["md_units"] = md["units"]
        r["rst_units"] = rst["units"]
        r["kinds"] = {"md": dict(Counter(k for k, _ in a)), "rst": dict(Counter(k for k, _ in b))}
        report[d] = r
    report["_totals"] = dict(totals)
    report["_docs"] = len(docs)
    OUT.write_text(json.dumps(report, ensure_ascii=False, indent=1), "utf-8")
    print(json.dumps(dict(totals)), len(docs))
    for d, r in report.items():
        if d.startswith("_"):
            continue
        flags = [k for k in ("unit_diffs", "table_diffs", "id_diffs", "state_diffs", "code_diffs", "link_diffs", "unresolved") if r.get(k)]
        if flags:
            print(d, {k: len(r[k]) for k in flags})


main()
