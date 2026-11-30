"""Construye las carpetas de actividad del workspace (herramienta de la recuperación).

Uso: python3 -I build.py <actividad> [...]
Copia por contenido según plan.tsv, escribe manifest.json y README.md, y deja las filas
de inventario en /tmp/recovery-tools/rows/<actividad>.json.
"""
import csv, hashlib, json, os, shutil, subprocess, sys
from pathlib import Path

sys.path.insert(0, "/tmp/recovery-tools")
from meta import A, RUN, COMMON_REC  # noqa: E402

REPO = Path("/tmp/w143-recovery")
WS = REPO / ".agents/workspace"
TOOLS = Path("/tmp/recovery-tools")
ROWS = TOOLS / "rows"; ROWS.mkdir(exist_ok=True)

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

# hashes registrados en la evidencia publicada y en autoridades RST
REG = {}
for line in (TOOLS / "registered.tsv").read_text().splitlines():
    f, field, ident, h = line.split("\t")
    REG.setdefault(h, []).append(f"doc/quality/experiments/{f}#{field.lstrip('.')}")
RST_REG = {  # prefijo…sufijo citado en RST
    "45b48b75": ("332a5e", "doc/knowledge-base/research/inference-qualification-analysis.rst (wer_paired.py, SHA-256 45b48b75…332a5e)"),
    "50347edd": ("", "doc/knowledge-base/research/search-and-retrieval-analysis.rst (fts_segments.py, SHA-256 50347edd…)"),
}

def registered(h):
    out = list(REG.get(h, []))
    for pre, (suf, where) in RST_REG.items():
        if h.startswith(pre) and h.endswith(suf):
            out.append(where)
    return out

ROLE = {"scripts": "script", "configuration": "configuration", "results": "result",
        "findings": "finding", "assignments": "assignment"}

def is_ancestor(c):
    return subprocess.run(["git", "-C", str(REPO), "merge-base", "--is-ancestor", c, "HEAD"]).returncode == 0

def git_commits(obj):
    out = {}
    def walk(o):
        if isinstance(o, dict):
            for k, v in o.items():
                walk(k); walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
        elif isinstance(o, str):
            for tok in o.replace(",", " ").replace("(", " ").replace(")", " ").split():
                if len(tok) in (7, 40) and all(ch in "0123456789abcdef" for ch in tok):
                    out[tok] = is_ancestor(tok)
    walk(obj)
    return out

def describe_origin(o):
    p = Path(o)
    if p.is_file() and p.stat().st_size <= 50 * 2**20:
        return {"sha256": sha(p), "size_bytes": p.stat().st_size}
    if p.is_dir():
        files = [f for f in p.rglob("*") if f.is_file()]
        return {"files": len(files), "size_bytes": sum(f.stat().st_size for f in files)}
    if p.is_file():
        return {"size_bytes": p.stat().st_size}
    return {}

def build(act):
    m = A[act]
    root = WS / act
    plan = [l.split("\t") for l in (TOOLS / "plan.tsv").read_text().splitlines() if l.startswith(act + "\t")]
    artifacts = []
    for _, src, dest in plan:
        dst = root / dest
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst)
        h_src, h_dst = sha(src), sha(dst)
        assert h_src == h_dst, src
        reg = registered(h_dst)
        artifacts.append({
            "path": dest, "role": ROLE[dest.split("/")[0]], "origin": src,
            "sha256": h_dst, "size_bytes": dst.stat().st_size,
            "registered_in": reg,
            "verification": "MATCHES_REGISTERED" if reg else "NO_REGISTERED_HASH",
            "disposition": "PRESERVED_AS_EVIDENCE",
        })
        if dest in IDENT.get(act, {}):
            artifacts[-1]["identity_evidence"] = IDENT[act][dest]
    notp = []
    with open(TOOLS / "not_preserved.tsv", encoding="utf-8") as fh:
        for r in csv.reader(fh, delimiter="\t"):
            if r and r[0] == act:
                d = {"origin": r[1], "disposition": r[2], "destination": r[3], "justification": r[4], "verification": r[5]}
                d.update(describe_origin(r[1]))
                notp.append(d)
    evidence = [{"path": p, "sha256_at_base": sha(REPO / p)} for p in m.get("published", [])]
    manifest = {
        "activity": act,
        "kind": m["kind"],
        "title": m["title"],
        "objective": m["objective"],
        "git": {"recovery": RUN, "origin": m.get("origin_git", {}),
                "origin_commits_in_history": git_commits(m.get("origin_git", {}))},
        "scope": {"write_scope": [f".agents/workspace/{act}/**"]},
        "provenance": dict(m.get("provenance", {}), recovered_by="knowledge-recovery (RUN-1.4.3, instrucción 1.4.3 §14-§21, §27-§32, §205)", recovered_on="2026-11-30"),
        "references": m.get("references", []),
        "dependencies": m.get("dependencies", []),
        "experimental_conditions": m.get("conditions"),
        "artifacts": artifacts,
        "not_preserved": notp,
        "evidence": evidence,
        "target_authorities": m["authorities"],
        "integration": {"state": "PENDING_INTEGRATION", "branch": RUN["branch"], "commit": None,
                        "note": "Contenido conservado como evidencia operativa; la autoridad canónica es target_authorities."},
        "reproduction": m.get("reproduce", []),
        "limitations": m.get("limitations", []),
        "recovery": COMMON_REC,
        "disposition": "PRESERVED_AS_EVIDENCE",
    }
    if act in VERIF:
        manifest["verification"] = VERIF[act]
    (root / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (root / "README.md").write_text(readme(act, m, manifest), encoding="utf-8")
    rows = [dict(activity=act, identity=Path(a["path"]).name, origin=a["origin"], sha256=a["sha256"],
                 registered=";".join(a["registered_in"]) or "-", verification=a["verification"],
                 disposition=a["disposition"], destination=f".agents/workspace/{act}/{a['path']}") for a in artifacts]
    rows += [dict(activity=act, identity=Path(n["origin"].split(" ")[0]).name or n["origin"], origin=n["origin"],
                  sha256=n.get("sha256", "-"), registered="-", verification=n["verification"],
                  disposition=n["disposition"], destination=n["destination"]) for n in notp]
    (ROWS / f"{act}.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1))
    print(act, len(artifacts), "preserved", len(notp), "not preserved")

def md_list(xs):
    return "\n".join(f"- {x}" for x in xs) if xs else "- (ninguno)"

def readme(act, m, man):
    arts = "\n".join(f"| `{a['path']}` | {a['role']} | `{a['sha256'][:12]}…` | {'coincide con ' + str(len(a['registered_in'])) + ' registro(s)' if a['registered_in'] else 'sin hash registrado'} |" for a in man["artifacts"])
    ev = md_list([f"`{e['path']}`" for e in man["evidence"]])
    au = md_list([f"`{a}`" for a in man["target_authorities"]])
    ver = ""
    if "verification" in man:
        ver = "\n## Verificación de la recuperación\n\n" + md_list(man["verification"]["summary"]) + "\n"
    has_scripts = any(a["role"] == "script" for a in man["artifacts"])
    naming = ("Los nombres de los guiones se conservan tal como se usaron (identidad por nombre y\nSHA-256), aunque no sigan *kebab-case*.\n") if has_scripts else ""
    np_ = md_list([f"`{n['origin']}` — {n['disposition']}: {n['justification']}" for n in man["not_preserved"]])
    return f"""# {m['title']}

Actividad `{act}` del Persistent Agent Workspace. Contenido operativo recuperado
de directorios temporales; **no es una autoridad**. La evidencia canónica y el
conocimiento consolidado están en las autoridades de destino.

## Objetivo

{m['objective']}

## Autoridades de destino

{au}

## Evidencia publicada

{ev}

## Artefactos conservados

| Ruta | Papel | SHA-256 | Identidad |
|---|---|---|---|
{arts}

{naming}
## Cómo reproducir

{md_list(m.get('reproduce', [])) if m.get('reproduce') else "- No aplica: la actividad conserva hallazgos operativos; su contenido canónico está en las autoridades de destino."}
{ver}
## Limitaciones

{md_list(m.get('limitations', []))}

## No conservado (con disposición)

{np_}

Procedencia completa, referencias, dependencias y condiciones: `manifest.json`.
"""

IDENT = json.loads((TOOLS / "ident.json").read_text())
VERIF = json.loads((TOOLS / "verif.json").read_text()) if (TOOLS / "verif.json").exists() else {}

if __name__ == "__main__":
    for a in sys.argv[1:]:
        build(a)
