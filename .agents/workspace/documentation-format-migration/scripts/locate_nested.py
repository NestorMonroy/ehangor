"""Localiza en el RST actual cada contenedor con literal anidado y propone su forma recuperada."""
import json, re, subprocess, sys, unicodedata
from pathlib import Path
from markdown_it.tree import SyntaxTreeNode
from myst_parser.parsers.mdit import create_md_parser
from myst_parser.config.main import MdParserConfig
from myst_parser.mdit_to_docutils.base import DocutilsRenderer
sys.path.insert(0, ".")
from tools.documentation.convert_markdown import escaped_plain, escape_text, TYPOGRAPHIC
BATCHES = ["627fee2", "0a68203", "708ccc5", "006b9ac", "5c38f45", "5ec0b9e"]
md = create_md_parser(MdParserConfig(enable_extensions={"colon_fence"}), DocutilsRenderer)
def git(*a): return subprocess.run(["git", *a], capture_output=True, text=True, check=True).stdout
def segments(node):
    """(es_codigo, texto) aplanando marcas interiores."""
    if node.type == "code_inline": return [(True, node.content)]
    if node.type == "text": return [(False, node.content)]
    if node.type == "softbreak": return [(False, " ")]
    r = []
    for c in node.children: r += segments(c)
    return r
def is_plain_run(s):
    return all(ch.isspace() or unicodedata.category(ch)[0] == "P" for ch in s)
def literal(s):
    # Un literal no puede empezar ni terminar con espacio (como el convertidor).
    return f"``{s}``"
def recovered(node, mark):
    segs = segments(node)
    merged = []
    for code, t in segs:
        if merged and not code and not merged[-1][0]: merged[-1] = (False, merged[-1][1] + t)
        else: merged.append((code, t))
    pieces = []  # (text, starts_with_markup, ends_with_markup)
    for code, t in merged:
        if code:
            lead = t[: len(t) - len(t.lstrip())]; trail = t[len(t.rstrip()):]
            if lead: pieces.append((lead, False, False))
            pieces.append((literal(t.strip()), True, True))
            if trail: pieces.append((trail, False, False))
        elif is_plain_run(t):
            pieces.append((escape_text(t), False, False))
        else:
            lead = t[: len(t) - len(t.lstrip())]; trail = t[len(t.rstrip()):]
            if lead: pieces.append((lead, False, False))
            pieces.append((f"{mark}{escape_text(t.strip())}{mark}", True, True))
            if trail: pieces.append((trail, False, False))
    out = ""
    prev_markup = False
    for text, start_m, end_m in pieces:
        if out and start_m and not out[-1].isspace() and prev_markup:
            out += "\\ "
        elif out and prev_markup and not start_m and text and not text[0].isspace() and not is_plain_run(text[0]):
            out += "\\ "
        out += text; prev_markup = end_m
    return out
items = []
for b in BATCHES:
    for path in git("diff", "--name-only", "--diff-filter=D", f"{b}^", b).split():
        if not path.endswith(".md"): continue
        tree = SyntaxTreeNode(md.parse(git("show", f"{b}^:{path}")))
        def walk(node, stack):
            if node.type in ("strong", "em") and any(n.type == "code_inline" for n in node.walk()) \
               and not any(n.type == "link" for n in node.walk()) and not any(s.type in ("strong","em","link") for s in stack):
                mark = "**" if node.type == "strong" else "*"
                current = f"{mark}{escaped_plain(node).strip()}{mark}"
                items.append({"batch": b, "path": path, "kind": node.type, "current": current, "recovered": recovered(node, mark)})
                return
            if node.type == "link" and any(n.type == "code_inline" for n in node.walk()):
                items.append({"batch": b, "path": path, "kind": "link", "text": "".join(t for _, t in segments(node)), "literals": [t for c, t in segments(node) if c]})
                return
            for ch in node.children: walk(ch, stack + [node])
        walk(tree, [])
json.dump(items, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
import collections
print(len(items), collections.Counter(i["kind"] for i in items))
