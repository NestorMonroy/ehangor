"""Enlaces y anclas de `README.md`, el único Markdown que se comprueba.

La documentación activa es solo reStructuredText desde la instrucción 1.4.0
(§125 a §131; ADR-0040). `README.md` sigue en Markdown por convención de la
plataforma, fuera de la raíz documental, y enlaza documentos de ella: el
verificador de enlaces (`check_links.py`) necesita sus enlaces relativos y las
anclas de sus encabezados, nada más. Este lector no interpreta listas, tablas,
metadatos ni secciones generadas; no lee ningún documento de la raíz
documental (§130: sin un lector Markdown para documentos que ya no existen).

- Referencias: enlaces `[texto](destino)` fuera de bloques de código; los que
  empiezan por `http://`, `https://` o `mailto:` son externos.
- Anclas: las de los encabezados con las reglas de GitHub (`anchors.py`).
"""

import re
from pathlib import Path

from tools.documentation.anchors import CODE_BLOCK, anchors_of
from tools.documentation.document_structure import (
    MARKDOWN,
    DocumentStructure,
    Reference,
)

LINK = re.compile(r"\]\(([^)\s]+)\)")
EXTERNAL = ("http://", "https://", "mailto:")


def read_readme(text: str, path: Path) -> DocumentStructure:
    """Enlaces y anclas de un `README.md`."""
    document = DocumentStructure(path=path, format=MARKDOWN, text=text)
    without_code = CODE_BLOCK.sub(lambda m: "\n" * m.group(0).count("\n"), text)
    for number, line in enumerate(without_code.splitlines(), start=1):
        for target in LINK.findall(line):
            kind = "external" if target.startswith(EXTERNAL) else "path"
            document.references.append(Reference(kind, target, number))
    document.anchors = anchors_of(text)
    return document
