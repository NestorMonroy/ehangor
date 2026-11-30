"""Correcciones de representación previas a la conversión (propuestas).

Cada una hace que la publicación muestre lo que el verificador ya lee; no
cambia palabras. Se aplican solo a la copia del piloto. Uso:
python -I precorrect.py RAIZ_DOCUMENTAL (con tools/ importable vía PYTHONPATH).
"""
import re
import sys
from pathlib import Path

from tools.documentation.convert_markdown import parse

base = Path(sys.argv[1])
CORRECTIONS = [
    # Barras dentro de código que GFM toma por separadores de celda.
    ("engineering/mechanism-inventory.md",
     "`python -m tools.repository.git_hooks commit-msg|pre-push|install|check`",
     "`python -m tools.repository.git_hooks commit-msg\\|pre-push\\|install\\|check`"),
    ("requirements/requirements-analysis.md",
     "archivo por lotes `URL | carpeta | nombre`",
     "archivo por lotes `URL \\| carpeta \\| nombre`"),
    ("requirements/requirements-analysis.md",
     "`--vidbee-priority user|subscription|background`",
     "`--vidbee-priority user\\|subscription\\|background`"),
    # Celda sobrante: la barra se escapa y el texto queda en la celda.
    ("requirements/supplementary-specification.md",
     "no cambia la identidad de una petición | UC-18 A9; vocabulario;",
     "no cambia la identidad de una petición \\| UC-18 A9; vocabulario;"),
    # Filas de tabla separadas por una línea en blanco: se unen a su tabla.
    ("architecture/00-vocabulary.md", "\n\n| **project lead** (Responsable", "\n| **project lead** (Responsable"),
    ("knowledge-base/research/sphinx-analysis.md", "\n\n| Linux y Windows |", "\n| Linux y Windows |"),
    ("quality/verification-model.md", "\n\n| Tabla de correspondencia aceptada", "\n| Tabla de correspondencia aceptada"),
    ("requirements/supplementary-specification.md", "\n\n| SUP-I03 |", "\n| SUP-I03 |"),
    # Texto pegado a una tabla: GFM lo publica como fila; se escribe como fila
    # (la página publicada no cambia; el verificador deja de leer un párrafo).
    ("project-management/iteration-plan-e2.md",
     "uc-10-purge-finished-jobs.md)).\n",
     "uc-10-purge-finished-jobs.md)). |  |  |  |  |\n"),
    ("project-management/iteration-plan-e2.md",
     "|---|---|---|---|---|\nEspecificaciones completas desde T49",
     "|---|---|---|---|---|\n| Especificaciones completas desde T49"),
]
for relative, old, new in CORRECTIONS:
    path = base / relative
    text = path.read_text("utf-8")
    count = text.count(old)
    if count == 0 and new in text:
        print(f"already {relative}"); continue
    assert count == 1, (relative, old, count)
    path.write_text(text.replace(old, new), "utf-8")
    print(f"replace {relative}: {old.strip()[:60]!r}")

# Marcadores <x> fuera de código que markdown-it toma por etiquetas HTML: la
# publicación no los muestra (<s> incluso tacha el texto). Se escapan.
CODE = re.compile(r"(`+)(?:.+?)\1")
for path in sorted(base.rglob("*.md")):
    if "knowledge-base/references" in path.as_posix():
        continue
    text = path.read_text("utf-8")
    tags: dict[int, set[str]] = {}
    for node in parse(text).walk():
        if node.type == "html_inline" and not str(node.content).startswith("<!--"):
            block = node
            while block is not None and not block.map:
                block = block.parent
            assert block is not None
            for number in range(block.map[0], block.map[1]):
                tags.setdefault(number, set()).add(str(node.content))
    if not tags:
        continue
    lines = text.split("\n")
    for number, found in sorted(tags.items()):
        line = lines[number]
        parts, position = [], 0
        for match in CODE.finditer(line):
            outside = line[position : match.start()]
            for tag in found:
                outside = outside.replace(tag, "\\" + tag)
            parts += [outside, match.group(0)]
            position = match.end()
        tail = line[position:]
        for tag in found:
            tail = tail.replace(tag, "\\" + tag)
        lines[number] = "".join(parts) + tail
        if lines[number] != line:
            print(f"escape {path.relative_to(base)}:{number + 1}: {sorted(found)}")
    path.write_text("\n".join(lines), "utf-8")
