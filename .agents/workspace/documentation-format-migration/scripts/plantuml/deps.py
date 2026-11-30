import ast,pathlib,sys
root=pathlib.Path('ehangor')
comps=[p.name for p in root.iterdir() if p.is_dir() and (p/'__init__.py').exists()]
edges={}; cr={}
for f in root.rglob('*.py'):
    c=f.relative_to(root).parts[0]
    if c not in comps: continue
    t=ast.parse(f.read_text())
    for n in ast.walk(t):
        mods=[]
        if isinstance(n,ast.Import): mods=[a.name for a in n.names]
        elif isinstance(n,ast.ImportFrom) and n.module: mods=[n.module]
        for m in mods:
            p=m.split('.')
            tgt=None
            if p[0]=='ehangor' and len(p)>1 and p[1] in comps and p[1]!=c: tgt=p[1]
            elif p[0]=='yt_dlp': tgt='yt_dlp'
            if tgt:
                d = cr if f.name=='composition_root.py' else edges
                d.setdefault((c,tgt),set()).add(str(f))
for k in sorted(edges): print(k[0],'->',k[1], len(edges[k]))
print('composition_root only:', sorted(k for k in cr if k not in edges))
