"""Literales anidados en negrita, cursiva o texto de enlace en el Markdown previo a la conversión."""
import json, subprocess, sys
from markdown_it.tree import SyntaxTreeNode
from myst_parser.parsers.mdit import create_md_parser
from myst_parser.config.main import MdParserConfig
from myst_parser.mdit_to_docutils.base import DocutilsRenderer
BATCHES = ["627fee2", "0a68203", "708ccc5", "006b9ac", "5c38f45", "5ec0b9e"]
md = create_md_parser(MdParserConfig(enable_extensions={"colon_fence"}), DocutilsRenderer)
def git(*a): return subprocess.run(["git", *a], capture_output=True, text=True, check=True).stdout
out = []
for b in BATCHES:
    deleted = git("diff", "--name-only", "--diff-filter=D", f"{b}^", b).split()
    for path in deleted:
        if not path.endswith(".md"): continue
        text = git("show", f"{b}^:{path}")
        tree = SyntaxTreeNode(md.parse(text))
        def walk(node, stack):
            if node.type == "code_inline":
                containers = [s for s in stack if s.type in ("strong", "em", "link")]
                if containers:
                    c = containers[-1]
                    def plain(n):
                        if n.type in ("text", "code_inline"): return n.content
                        if n.type == "softbreak": return " "
                        return "".join(plain(x) for x in n.children)
                    out.append({"batch": b, "path": path, "container": c.type, "literal": node.content, "container_text": plain(c), "line": (c.map or [None])[0] if hasattr(c, "map") else None})
            for ch in node.children:
                walk(ch, stack + [node])
        walk(tree, [])
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
import collections
print(len(out), collections.Counter(o["container"] for o in out), collections.Counter(o["batch"] for o in out))
