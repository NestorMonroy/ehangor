"""Rutas que existieron en el historial y ya no están en HEAD. Uso: removed_paths.py REPO SALIDA.json"""
import json, subprocess, sys, collections
repo, out = sys.argv[1], sys.argv[2]
run = lambda *a: subprocess.run(["git", "-C", repo, *a], check=True, capture_output=True, text=True).stdout
head = set(run("ls-tree", "-r", "--name-only", "HEAD").splitlines())
head_dirs = {"/".join(p.split("/")[:k]) for p in head for k in range(1, 3)}
log = run("log", "--diff-filter=D", "--name-only", "--format=@%h %cs %s")
deleted = {}
commit = None
for line in log.splitlines():
    if line.startswith("@"):
        commit = line[1:]
    elif line and line not in head and line not in deleted:
        deleted[line] = commit  # el primer encontrado es el borrado más reciente
dirs = collections.defaultdict(list)
for p, c in deleted.items():
    parts = p.split("/")
    key = "/".join(parts[:2]) if len(parts) > 2 else (parts[0] if len(parts) > 1 else "(raíz)")
    if key not in head_dirs:
        dirs[key].append(c)
docs = {p: c for p, c in deleted.items() if p.lower().endswith((".md", ".mdx", ".rst", ".txt")) and "/res/" not in p and "fastlane" not in p and "changelog" not in p.lower()}
result = {
    "removed_dirs": {k: {"files": len(v), "deleted_in": collections.Counter(v).most_common(1)[0][0]} for k, v in sorted(dirs.items())},
    "removed_docs": docs,
}
open(out, "w").write(json.dumps(result, ensure_ascii=False, indent=1))
print(f"{repo}: {len(deleted)} rutas borradas; {len(result['removed_dirs'])} directorios desaparecidos; {len(docs)} documentos borrados")
