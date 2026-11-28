r"""Literales técnicos de la documentación: fuente RST frente al sitio construido.

Responde, sobre la raíz documental y su construcción HTML con la
configuración real (instrucción 1.4.0, §131; estándar RST, §6.1 y R17):

- literals: ¿cada literal en línea de la fuente (````texto````) aparece igual,
  como código, en la página construida? Un literal que falta indica un
  carácter alterado o un literal que la construcción no reconoció.
- typography: ¿qué palabras del texto publicado (fuera de código) llevan un
  carácter tipográfico (raya, puntos suspensivos, comillas curvas o «»)
  que no está en la fuente? Son las que cambió la transformación tipográfica
  de Sphinx (``smartquotes``). Se marcan como significativas las que tienen
  forma de opción (``--x``), de puntos suspensivos pegados a un nombre o de
  apóstrofo dentro de una palabra; el resto son comillas de cita en el texto.
- nested: ¿cuántas negritas o cursivas conservan caracteres escapados
  (``\-``, ``\.``, ``\'``, ``\"``)? Es la huella de un literal que el
  convertidor de la 1.3.0 escribió como texto de la marca exterior.

Uso, desde la raíz del repositorio, después de construir:

    uv run sphinx-build -E -W -q -b html doc /tmp/site
    uv run python tools/experiments/technical_literals.py --html /tmp/site
        [--documentation-root doc] [--output RUTA]

Escribe un JSON con los conteos y los casos. Termina con 0 si no falta ningún
literal ni hay alteraciones significativas, y con 1 en otro caso. No es código
de producción: no lo importa el paquete ni lo ejecuta pytest.
"""

import argparse
import html
import json
import re
import sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from typing import TypedDict

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.documentation.rst_standard import literal_lines  # noqa: E402

INLINE_LITERAL = re.compile(r"(?<![`\\])``(?!`)(.+?)(?<!`)``(?!`)")
TYPOGRAPHIC = {
    "\u2013": "--",
    "\u2014": "---",
    "\u2026": "...",
    "\u201c": '"',
    "\u201d": '"',
    "\u2018": "'",
    "\u2019": "'",
    "\u00ab": '"',
    "\u00bb": '"',
}
TOKEN = re.compile("\\S*[" + "".join(TYPOGRAPHIC) + "]\\S*")
SIGNIFICANT = re.compile(r"--\w|\w\.\.\.\w|\w'\w")
MARKED = re.compile(r"(?<![*\\])(\*\*?)(?!\s)(.+?)(?<!\s)\1(?!\*)")
ESCAPED = re.compile(r"\\[-.'\"]")


class DocumentResult(TypedDict):
    """Resultado de un documento frente a su página."""

    literals: int
    missing: list[str]
    altered: list[str]
    nested: list[str]


class PageText(HTMLParser):
    """Texto del artículo principal y textos de sus elementos de código."""

    def __init__(self) -> None:
        """Empieza fuera del artículo."""
        super().__init__()
        self.text: list[str] = []
        self.codes: list[str] = []
        self._code: list[str] | None = None
        self._skip = 0
        self._main = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        """Entra en el artículo, en un elemento de código o en un bloque."""
        if tag == "article" and (self._main or ("role", "main") in attrs):
            self._main += 1
        if tag in ("script", "style", "pre"):
            self._skip += 1
        if tag == "code" and self._code is None:
            self._code = []

    def handle_endtag(self, tag: str) -> None:
        """Sale de lo que abrió la etiqueta."""
        if tag == "article" and self._main:
            self._main -= 1
        if tag in ("script", "style", "pre"):
            self._skip -= 1
        if tag == "code" and self._code is not None:
            if self._main:
                self.codes.append(" ".join("".join(self._code).split()))
            self._code = None

    def handle_data(self, data: str) -> None:
        """Acumula el texto en el código abierto o en el texto del artículo."""
        if not self._main or self._skip:
            return
        if self._code is not None:
            self._code.append(data)
        else:
            self.text.append(data)


def source_literals(text: str) -> list[str]:
    """Literales en línea de la fuente, fuera de los bloques literales."""
    lines = text.splitlines()
    skipped = literal_lines(lines)
    found: list[str] = []
    for index, line in enumerate(lines):
        if index in skipped:
            continue
        found += [" ".join(m.group(1).split()) for m in INLINE_LITERAL.finditer(line)]
    return found


def nested_residue(text: str) -> list[str]:
    """Negritas o cursivas con caracteres escapados, fuera de bloques literales."""
    lines = text.splitlines()
    skipped = literal_lines(lines)
    return [
        match.group(0)
        for index, line in enumerate(lines)
        if index not in skipped
        for match in MARKED.finditer(line)
        if ESCAPED.search(match.group(2))
    ]


def examine(source: Path, page: Path) -> DocumentResult:
    """Resultado de un documento frente a su página."""
    text = source.read_text("utf-8")
    parsed = PageText()
    parsed.feed(page.read_text("utf-8"))
    codes = set(parsed.codes)
    literals = source_literals(text)
    missing = sorted({lit for lit in literals if html.unescape(lit) not in codes})
    published = " ".join(parsed.text)
    altered = [
        "".join(TYPOGRAPHIC.get(c, c) for c in token)
        for token in TOKEN.findall(published)
        if token not in text
    ]
    return {
        "literals": len(literals),
        "missing": missing,
        "altered": altered,
        "nested": nested_residue(text),
    }


def main() -> int:
    """Examina la raíz y escribe el resultado."""
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    parser.add_argument("--documentation-root", type=Path, default=Path("doc"))
    parser.add_argument("--html", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    arguments = parser.parse_args()
    root: Path = arguments.documentation_root
    documents: dict[str, DocumentResult] = {}
    for source in sorted(root.rglob("*.rst")):
        relative = source.relative_to(root)
        if relative.parts[0] == "_build":
            continue
        page = arguments.html / relative.with_suffix(".html")
        if page.is_file():
            documents[relative.as_posix()] = examine(source, page)
    literals = sum(d["literals"] for d in documents.values())
    missing = {k: d["missing"] for k, d in documents.items() if d["missing"]}
    altered: Counter[str] = Counter()
    for document in documents.values():
        altered.update(document["altered"])
    significant = sorted(t for t in altered if SIGNIFICANT.search(t))
    nested = {k: d["nested"] for k, d in documents.items() if d["nested"]}
    result = {
        "documents": len(documents),
        "literals": literals,
        "missing_literals": missing,
        "altered_tokens": dict(sorted(altered.items())),
        "significant_alterations": significant,
        "nested_residue": nested,
    }
    print(
        f"documents: {len(documents)}; literals: {literals}; missing: "
        f"{sum(len(v) for v in missing.values())}; altered tokens: "
        f"{sum(altered.values())}; significant: {len(significant)}; nested "
        f"residue: {sum(len(v) for v in nested.values())}"
    )
    if arguments.output:
        arguments.output.write_text(
            json.dumps(result, ensure_ascii=False, indent=1) + "\n", "utf-8"
        )
    return 1 if missing or significant else 0


if __name__ == "__main__":
    sys.exit(main())
