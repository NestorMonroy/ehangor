"""Enlaces, anclas, etiquetas y términos de la documentación propia.

Comprueba, sobre la estructura común de cada documento
(`document_structure.py`), con independencia de su formato:

- Markdown: cada enlace relativo `[texto](destino)` de la raíz documental y de
  `README.md` apunta a un archivo existente y, si lleva ancla y el destino es
  Markdown, a un encabezado de ese archivo (reglas de anclas de GitHub,
  `anchors.py`).
- reStructuredText: cada `:doc:` nombra un documento existente (relativo al
  documento o, con `/`, a la raíz documental); cada `:ref:` una etiqueta
  definida en algún documento RST; cada `:term:` un término de un `glossary`;
  y ninguna etiqueta se define en dos documentos (Sphinx las trata como
  globales). Los enlaces con URI relativa se comprueban como los de Markdown;
  `:download:` nombra un archivo existente. Además, la forma que fija el
  estándar RST donde admite criterio automático (R1, R2, R3, R6 y R15;
  `rst_standard.py`).
- Raíz mixta durante una conversión por lotes: un ancla sola `[t](#x)` de un
  documento Markdown puede nombrar una etiqueta del proyecto (como en MyST), y
  las etiquetas `(x)=` de MyST cuentan como las de RST. Una referencia de una
  clase que no se sabe comprobar es un problema, no se omite.

El material de terceros (`knowledge-base/references/`) se informa aparte y no
hace fallar la verificación: no se modifica.

Es la misma condición que comprobaba el verificador del modelo de requisitos
(separada de él en la instrucción 1.2.1, §77 a §81: es calidad documental, no
consistencia de requisitos). La construcción con Sphinx comprueba lo que
publica el sitio; esta herramienta examina además `README.md` con las reglas
de GitHub, donde se leen los documentos en el repositorio.

Uso, desde la raíz del repositorio:

    uv run python -m tools.documentation.check_links [--root RUTA]
        [--documentation-root docs/source]

Termina con 0 sin problemas propios, con 1 si hay alguno y con 2 (sin
veredicto) si falta `README.md` o la raíz documental, si no hay ningún
documento o si un documento no se puede interpretar.
"""

import argparse
import sys
from dataclasses import dataclass, field
from pathlib import Path

from tools.documentation.document_structure import (
    DocumentStructure,
    InterpretationError,
    Reference,
)
from tools.documentation.layout import DOCUMENTATION_ROOT, THIRD_PARTY_MATERIAL
from tools.documentation.rst_standard import standard_problems
from tools.documentation.source_documents import SUFFIXES, all_documents, read_document

PASS, FAIL, REFUSED = 0, 1, 2


def _path_problem(
    document: DocumentStructure,
    target: str,
    anchors: dict[Path, set[str]],
    labels: dict[str, list[DocumentStructure]],
) -> str | None:
    """Problema de un enlace por ruta, o None.

    Un ancla sola (`#x`) nombra un encabezado del documento o, como en MyST,
    una etiqueta del proyecto (forma de los documentos Markdown que citan uno
    ya convertido a RST); un ancla tras una ruta, un encabezado o una etiqueta
    de ese documento (anclas de GitHub en Markdown; identificadores y
    etiquetas en RST).
    """
    target_path, _, fragment = target.partition("#")
    source = document.path
    destination = (source.parent / target_path).resolve() if target_path else source
    if not destination.exists():
        return f"missing {target}"
    if not fragment or destination.suffix not in SUFFIXES:
        return None
    if fragment in anchors.get(destination.resolve(), set()):
        return None
    if not target_path and fragment.lower() in labels:
        return None
    return f"missing anchor {target}"


def _download_problem(
    document: DocumentStructure, target: str, base: Path
) -> str | None:
    """Problema de un `:download:` (archivo relativo al documento o a la raíz)."""
    path = (
        base / target.lstrip("/")
        if target.startswith("/")
        else document.path.parent / target
    )
    return None if path.is_file() else f"missing file {target}"


def _doc_problem(document: DocumentStructure, target: str, base: Path) -> str | None:
    """Problema de un `:doc:`, o None."""
    stem = (
        (base / target.lstrip("/"))
        if target.startswith("/")
        else (document.path.parent / target)
    )
    if any(stem.with_name(stem.name + suffix).is_file() for suffix in SUFFIXES):
        return None
    return f"missing document {target}"


@dataclass
class Population:
    """Documentos leídos, sus anclas, sus etiquetas y los términos definidos."""

    base: Path
    documents: list[DocumentStructure]
    anchors: dict[Path, set[str]] = field(default_factory=dict)
    labels: dict[str, list[DocumentStructure]] = field(default_factory=dict)
    terms: set[str] = field(default_factory=set)

    def __post_init__(self) -> None:
        """Índices de anclas, etiquetas y términos."""
        for document in self.documents:
            self.anchors[document.path.resolve()] = document.anchors
            for label in document.labels:
                self.labels.setdefault(label.lower(), []).append(document)
            self.terms |= document.terms

    def problem(self, document: DocumentStructure, reference: Reference) -> str | None:
        """Problema de una referencia, o None; una clase desconocida es problema."""
        kind, target = reference.kind, reference.target
        if kind == "external":
            return None
        if kind == "path":
            return _path_problem(document, target, self.anchors, self.labels)
        if kind == "doc":
            return _doc_problem(document, target, self.base)
        if kind == "download":
            return _download_problem(document, target, self.base)
        if kind == "ref":
            known = target.lower() in self.labels
            return None if known else f"undefined label {target}"
        if kind == "term":
            return None if target in self.terms else f"undefined term {target}"
        return f"unchecked reference kind {kind}: {target}"


def link_problems(
    root: Path, documentation: Path = DOCUMENTATION_ROOT
) -> tuple[list[str], list[str]]:
    """Problemas propios y del material de terceros."""
    root = root.resolve()
    base = root / documentation
    paths = [*all_documents(base), root / "README.md"]
    population = Population(base, [read_document(path) for path in paths])
    third_party_root = (base / THIRD_PARTY_MATERIAL).resolve()
    own: list[str] = []
    third_party: list[str] = []
    for document in population.documents:
        relative = document.path.relative_to(root)
        found = [
            f"{relative}: {problem}"
            for reference in document.references
            if (problem := population.problem(document, reference))
        ]
        if document.path.is_relative_to(third_party_root):
            third_party += found
            continue
        own += found
        own += [
            f"{relative}: {problem}"
            if problem[0].isalpha()
            else f"{relative}:{problem}"
            for problem in standard_problems(document)
        ]
    for label, owners in sorted(population.labels.items()):
        if len(owners) > 1:
            names = ", ".join(str(d.path.relative_to(root)) for d in owners)
            own.append(f"label {label} defined in more than one document: {names}")
    return own, third_party


def main(argv: list[str] | None = None) -> int:
    """Comprueba los enlaces: 0 sin problemas, 1 con problemas, 2 sin veredicto."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--documentation-root", type=Path, default=DOCUMENTATION_ROOT)
    arguments = parser.parse_args(argv)
    root = arguments.root.resolve()
    base = root / arguments.documentation_root
    missing = [p for p in (root / "README.md", base) if not p.exists()]
    if missing or not all_documents(base):
        for path in missing:
            print(f"{path.relative_to(root).as_posix()}: canonical input missing")
        if not missing:
            print(f"{arguments.documentation_root.as_posix()}: no document")
        print("links: REFUSED (no verdict emitted)")
        return REFUSED
    try:
        own, third_party = link_problems(root, arguments.documentation_root)
    except InterpretationError as error:
        print(error)
        print("links: REFUSED (no verdict emitted)")
        return REFUSED
    for problem in own:
        print(problem)
    print(
        f"links: {len(own)} broken; "
        f"third-party (not modified, not failing): {len(third_party)}"
    )
    return PASS if not own else FAIL


if __name__ == "__main__":
    sys.exit(main())
