import ast, pathlib, re, sys
root = pathlib.Path(sys.argv[1])
names = set()
files = [p for d in ("ehangor", "scripts", "tests") for p in (root / d).rglob("*.py")]
for p in files:
    tree = ast.parse(p.read_text("utf-8"))
    for n in ast.walk(tree):
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            names.add(n.name)
        elif isinstance(n, ast.arg):
            names.add(n.arg)
        elif isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store):
            names.add(n.id)
        elif isinstance(n, ast.Attribute) and isinstance(n.ctx, ast.Store):
            names.add(n.attr)
tokens = set()
for name in names:
    for part in re.split(r"_|(?<=[a-z])(?=[A-Z])", name):
        if part:
            tokens.add(part.lower())
print(len(files), "files", len(names), "identifiers", len(tokens), "tokens")
words = set()
d = pathlib.Path("/usr/share/dict/words")
if d.exists():
    words = {w.strip().lower() for w in d.read_text(errors="ignore").split()}
rest = sorted(t for t in tokens if t not in words and not t.isdigit())
print(len(rest), "tokens not in dictionary")
print(" ".join(rest))
