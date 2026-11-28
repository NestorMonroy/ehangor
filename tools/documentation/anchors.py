"""Anclas de los encabezados de Markdown con las reglas de GitHub.

Las usa el lector de Markdown (`markdown_reader.py`) para que el verificador
de enlaces (`check_links.py`) compruebe las anclas de `README.md` y de los
Markdown de fuera de la raíz documental como las resuelve GitHub. Desde la
1.4.0 la construcción con Sphinx no lee Markdown (MyST retirado).
"""

import re
import unicodedata
from collections import Counter

HEADING = re.compile(r"^#{1,6} (.+)$", re.MULTILINE)
CODE_BLOCK = re.compile(r"```.*?```", re.DOTALL)


def github_anchor(heading: str) -> str:
    """Ancla que GitHub genera para un encabezado."""
    text = re.sub(r"[`*_]|\[([^\]]*)\]\([^)]*\)", r"\1", heading.strip()).lower()
    kept = "".join(
        character
        for character in text
        if character in " -" or unicodedata.category(character)[0] in "LN"
    )
    return kept.replace(" ", "-")


def anchors_of(text: str) -> set[str]:
    """Anclas de los encabezados, con sufijos para los repetidos."""
    seen: Counter[str] = Counter()
    anchors: set[str] = set()
    for heading in HEADING.findall(CODE_BLOCK.sub("", text)):
        anchor = github_anchor(heading)
        anchors.add(anchor if not seen[anchor] else f"{anchor}-{seen[anchor]}")
        seen[anchor] += 1
    return anchors
