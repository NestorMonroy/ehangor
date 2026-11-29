"""Enlaces, anclas, etiquetas y términos de la documentación propia.

Comprueba, sobre la estructura común de cada documento
(`document_structure.py`):

- Raíz documental solo en reStructuredText (instrucción 1.4.0, §125 a §131;
  ADR-0040): un archivo `.md` dentro de ella es un problema propio.
- `README.md` (Markdown por convención de la plataforma, fuera de la raíz):
  cada enlace relativo `[texto](destino)` apunta a un archivo existente y, si
  lleva ancla y el destino es Markdown, a un encabezado de ese archivo (reglas
  de anclas de GitHub, `anchors.py`).
- reStructuredText: cada `:doc:` nombra un documento existente (relativo al
  documento o, con `/`, a la raíz documental); cada `:ref:` una etiqueta
  definida en algún documento RST; cada `:term:` un término de un `glossary`;
  y ninguna etiqueta se define en dos documentos (Sphinx las trata como
  globales). Los enlaces con URI relativa se comprueban como los de Markdown;
  `:download:` nombra un archivo existente, también fuera de la raíz (el
  material de terceros de `reference-material/`). Además, la forma que fija el
  estándar RST donde admite criterio automático (R1, R2, R3, R6 y R15;
  `rst_standard.py`). Una referencia de una clase que no se sabe comprobar es
  un problema, no se omite.

No hay material de terceros dentro de la raíz documental (ADR-0040): todo
problema es propio y hace fallar la verificación.

Es la misma condición que comprobaba el verificador del modelo de requisitos
(separada de él en la instrucción 1.2.1, §77 a §81: es calidad documental, no
consistencia de requisitos). La construcción con Sphinx comprueba lo que
publica el sitio; esta herramienta examina además `README.md` con las reglas
de GitHub, donde se leen los documentos en el repositorio.

Uso, desde la raíz del repositorio:

    uv run python -m tools.documentation.check_links [--root RUTA]
        [--documentation-root doc]

Termina con 0 sin problemas, con 1 si hay alguno y con 2 (sin veredicto) si
falta `README.md` o la raíz documental, si no hay ningún documento RST o si un
documento no se puede interpretar.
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
from tools.documentation.layout import DOCUMENTATION_ROOT
from tools.documentation.readme_reader import read_readme
from tools.documentation.rst_standard import standard_problems
from tools.documentation.source_documents import read_document

PASS, FAIL, REFUSED = 0, 1, 2


def _path_problem(
    document: DocumentStructure, target: str, anchors: dict[Path, set[str]]
) -> str | None:
    """Problema de un enlace por ruta, o None.

    Un ancla nombra un encabezado o una etiqueta del documento de destino
    (anclas de GitHub en Markdown; identificadores y etiquetas en RST).
    """
    target_path, _, fragment = target.partition("#")
    source = document.path
    destination = (source.parent / target_path).resolve() if target_path else source
    if not destination.exists():
        return f"missing {target}"
    if not fragment or destination.suffix not in (".rst", ".md"):
        return None
    if fragment in anchors.get(destination.resolve(), set()):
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
    if stem.with_name(stem.name + ".rst").is_file():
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
            return _path_problem(document, target, self.anchors)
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


# Salida de la construcción dentro de la raíz documental (`doc/_build`): tiene
# copias de los archivos de `:download:` (los Markdown de terceros, entre
# ellas), que no son documentos.
BUILD_OUTPUT = "_build"


def _files(base: Path, pattern: str) -> list[Path]:
    """Archivos de la raíz con el patrón dado, sin la salida de la construcción."""
    return sorted(
        path
        for path in base.rglob(pattern)
        if path.is_file() and path.relative_to(base).parts[0] != BUILD_OUTPUT
    )


def rst_documents(base: Path) -> list[Path]:
    """Documentos RST de la raíz documental, ordenados."""
    return _files(base, "*.rst")


def markdown_documents(base: Path) -> list[Path]:
    """Archivos Markdown dentro de la raíz documental (no debería haber)."""
    return _files(base, "*.md")


def link_problems(root: Path, documentation: Path = DOCUMENTATION_ROOT) -> list[str]:
    """Problemas de la raíz documental y de README.md."""
    root = root.resolve()
    base = root / documentation
    readme = root / "README.md"
    documents = [read_document(path) for path in rst_documents(base)]
    documents.append(read_readme(readme.read_text("utf-8"), readme.resolve()))
    population = Population(base, documents)
    own = [
        f"{path.relative_to(root)}: Markdown document in the documentation root"
        " (reStructuredText only)"
        for path in markdown_documents(base)
    ]
    for document in population.documents:
        relative = document.path.relative_to(root)
        own += [
            f"{relative}: {problem}"
            for reference in document.references
            if (problem := population.problem(document, reference))
        ]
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
    return own


def main(argv: list[str] | None = None) -> int:
    """Comprueba los enlaces: 0 sin problemas, 1 con problemas, 2 sin veredicto."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--documentation-root", type=Path, default=DOCUMENTATION_ROOT)
    arguments = parser.parse_args(argv)
    root = arguments.root.resolve()
    base = root / arguments.documentation_root
    missing = [p for p in (root / "README.md", base) if not p.exists()]
    if missing or not rst_documents(base):
        for path in missing:
            print(f"{path.relative_to(root).as_posix()}: canonical input missing")
        if not missing:
            print(f"{arguments.documentation_root.as_posix()}: no document")
        print("links: REFUSED (no verdict emitted)")
        return REFUSED
    try:
        own = link_problems(root, arguments.documentation_root)
    except InterpretationError as error:
        print(error)
        print("links: REFUSED (no verdict emitted)")
        return REFUSED
    for problem in own:
        print(problem)
    print(f"links: {len(own)} broken")
    return PASS if not own else FAIL


if __name__ == "__main__":
    sys.exit(main())
