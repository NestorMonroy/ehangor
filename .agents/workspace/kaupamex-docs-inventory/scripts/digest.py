"""Per-file digest of reStructuredText/text sources at a fixed commit.

Usage: python3 -I digest.py <repo> <commit> <pathspec> <out-dir>
Writes one digest per file and prints a TSV summary
(path, lines, headings, refs, norms, definitions, title).
"""
import pathlib
import re
import subprocess
import sys

repo, commit, spec, out = sys.argv[1:5]
UNDER = re.compile(r"^[=\-~^\"'`#*+]{3,}\s*$")
REF = re.compile(r":(?:ref|doc|term):`([^`]+)`")
NORM = re.compile(r"\b(DEBE|DEBERÁ|deberá|debe|MUST|SHALL|prohibid[oa]|obligatori[oa]|no se permite|NUNCA|SIEMPRE|prevalece)\b")
DEFN = re.compile(r"^\s*\*\*[^*]{2,60}\*\*\s*(?:es|son|—|-|:)\s")
META = re.compile(r"^\s*:(estado|tipo|version|versión|autor|fecha[a-z_]*|artefacto|dominio|clasificacion|clasificación):\s*(.*)$")

files = subprocess.run(["git", "-C", repo, "ls-tree", "-r", "--name-only", commit, "--", spec],
                       capture_output=True, text=True, check=True).stdout.split()
outdir = pathlib.Path(out)
outdir.mkdir(parents=True, exist_ok=True)
for path in files:
    if path.endswith(".pdf"):
        print(f"{path}\t0\t0\t0\t0\t0\t(pdf)")
        continue
    text = subprocess.run(["git", "-C", repo, "show", f"{commit}:{path}"],
                          capture_output=True, text=True, errors="replace", check=True).stdout
    lines = text.splitlines()
    heads, refs, norms, defs, meta = [], [], [], [], []
    for i, line in enumerate(lines):
        if i and UNDER.match(line) and lines[i - 1].strip() and not UNDER.match(lines[i - 1]):
            heads.append(lines[i - 1].strip())
        refs += REF.findall(line)
        if NORM.search(line):
            norms.append(line.strip())
        if DEFN.match(line):
            defs.append(line.strip())
        m = META.match(line)
        if m:
            meta.append(f"{m.group(1)}={m.group(2).strip()}")
    toc = [l.strip() for l in lines if re.match(r"^\s{3}[a-z0-9_./-]+$", l)]
    title = heads[0] if heads else (lines[0].strip() if lines else "")
    digest = [f"# {path}", f"lines={len(lines)}", "meta: " + "; ".join(meta),
              "headings:", *("  - " + h for h in heads), "toctree-like:", *("  " + t for t in toc[:40]),
              "refs: " + ", ".join(sorted(set(refs))), "definitions:", *("  " + d[:200] for d in defs),
              "norms:", *("  " + n[:200] for n in norms[:60])]
    (outdir / (path.replace("/", "__") + ".txt")).write_text("\n".join(digest), "utf-8")
    print(f"{path}\t{len(lines)}\t{len(heads)}\t{len(set(refs))}\t{len(norms)}\t{len(defs)}\t{title[:90]}")
