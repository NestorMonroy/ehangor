"""Reescribe los :doc: hacia el material de terceros trasladado (uso único)."""
import os, re, sys
from pathlib import Path
ROLE = re.compile(r":doc:`([^`<]*?)\s*</knowledge-base/references/((?:clean-code-guidelines|naming-principles)/[^>`]+)>`")
count = 0
for path in sorted(Path("doc").rglob("*.rst")):
    text = path.read_text("utf-8")
    def sub(m):
        global count
        count += 1
        target = Path("reference-material") / f"{m.group(2)}.md"
        assert target.is_file(), target
        rel = os.path.relpath(target, path.parent)
        return f":download:`{m.group(1)} <{rel}>`"
    new = ROLE.sub(sub, text)
    if new != text:
        path.write_text(new, "utf-8")
        print(path)
print("rewritten", count, file=sys.stderr)
