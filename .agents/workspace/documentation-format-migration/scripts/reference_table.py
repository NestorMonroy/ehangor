"""Genera las filas del inventario de reference-material/ (uso único)."""
import re, subprocess, sys
files = subprocess.run(["git", "ls-files", "reference-material"], capture_output=True, text=True, check=True).stdout.split()
out = []
for f in sorted(files):
    text = open(f, encoding="utf-8").read()
    m = re.search(r"^title:\s*(.+?)\s*$", text, re.M)
    title = m.group(1) if m else re.search(r"^#+\s*(.+?)\s*$", text, re.M).group(1)
    c = re.search(r"^category:\s*\n\s*-\s*(.+?)\s*$", text, re.M)
    name = f.removeprefix("reference-material/")
    group = name.split("/")[0]
    out.append(f"   * - :download:`{name} <../../../{f}>`\n     - {title}\n     - {c.group(1) if c else '—'}")
print("\n".join(out))
print(len(files), file=sys.stderr)
