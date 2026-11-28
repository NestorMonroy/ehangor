"""Navegación documental: entradas de `toctree` rotas y documentos huérfanos.

Recorre los `toctree` desde el documento raíz de una raíz documental
configurable (`doc/` desde la 1.3.0) y comprueba dos
cosas:

1. **Entrada rota:** una entrada de `toctree` que no nombra ningún documento de
   la población, o un patrón de `:glob:` que no casa con ninguno.
2. **Documento huérfano:** un documento de la población al que no se llega
   desde el documento raíz siguiendo `toctree`.

Lee la directiva `.. toctree::` de reStructuredText, el único formato de la
documentación desde la 1.4.0 (la lectura de los bloques `{toctree}` de MyST se
retiró con MyST; recuperable con Git). Las entradas siguen la semántica de
Sphinx: una entrada es un nombre de documento relativo al documento que la
contiene, o a la raíz si empieza por `/`; no se completa con `/index`. Admite
`Título <destino>`, `self` y direcciones externas, y salta los `toctree` que
aparecen dentro de un bloque literal (un ejemplo no es navegación). Las entradas
de un documento huérfano también se comprueban.

**Excepción declarada:** un documento con el campo `:orphan:` al principio no se
cuenta como huérfano; se informa aparte con su número. Es la misma marca que
Sphinx respeta.

Uso, desde la raíz del repositorio:

    uv run python tools/documentation/check_toctree.py --root doc

Opciones: `--root-document` (por omisión `index`, como `root_doc` de Sphinx),
`--suffix` (por omisión `.rst`) y `--exclude`, patrones relativos a la
raíz que quedan fuera de la población.

Salidas: 0 si no hay entradas rotas ni huérfanos; 1 si hay alguno; 2 (sin
veredicto) si la raíz no existe, la población está vacía o falta el documento
raíz. No usa la red ni un clon de otro repositorio.

Procedencia: diseño propio de ehangor. El problema y tres lecciones (expandir
`:glob:`, saltar bloques literales, comprobar también los huérfanos) se
conocieron al investigar `src/verify/check_rst_toctree.py` de Thyrox en el
commit `5bc5c6b295c8b698eb036af748a14dfc45044807`. En la 1.2.0 no se copió
su código porque se leyó la falta de licencia declarada como falta de
autorización; desde la 1.3.0 (§38) el traslado está autorizado y este diseño
propio se conserva por suficiente y probado (§47).
"""

import argparse
import re
import sys
from dataclasses import dataclass, field
from fnmatch import fnmatchcase
from pathlib import Path, PurePosixPath

PASS, FAIL, REFUSED = 0, 1, 2
DEFAULT_SUFFIXES = (".rst",)
RST_TOCTREE = re.compile(r"^(?P<indent>\s*)\.\.\s+toctree::\s*$")
RST_LITERAL_DIRECTIVE = re.compile(
    r"^(?P<indent>\s*)\.\.\s+(?:code-block|code|sourcecode|literalinclude|raw)::"
)
OPTION = re.compile(r"^:(?P<name>[\w-]+):(?P<value>.*)$")
EXPLICIT_TITLE = re.compile(r"^(?P<title>.*?)\s*<(?P<target>[^<>]+)>$")
GLOB_CHARACTERS = re.compile(r"[*?\[]")
EXTERNAL = re.compile(r"^(?:[a-z][a-z0-9+.-]*://|mailto:)", re.IGNORECASE)
RST_ORPHAN = re.compile(r"^:orphan:\s*$")


@dataclass
class Toctree:
    """Un `toctree` de un documento: sus opciones y sus entradas con su línea."""

    glob: bool = False
    entries: list[tuple[int, str]] = field(default_factory=list)


@dataclass
class Report:
    """Resultado de la comprobación sobre una raíz documental."""

    population: int = 0
    reachable: int = 0
    broken: list[str] = field(default_factory=list)
    orphans: list[str] = field(default_factory=list)
    declared_orphans: list[str] = field(default_factory=list)


def add_line(toctree: Toctree, text: str, number: int) -> None:
    """Añade una opción o una entrada al `toctree`."""
    if not text:
        return
    option = OPTION.match(text)
    if option:
        toctree.glob = toctree.glob or option.group("name") == "glob"
        return
    toctree.entries.append((number, text))


def indentation(line: str) -> int:
    """Sangría de una línea en caracteres."""
    return len(line) - len(line.lstrip())


def indented_block_end(lines: list[str], start: int, indent: int) -> int:
    """Índice de la primera línea no vacía con sangría menor o igual que `indent`."""
    index = start
    while index < len(lines) and (
        not lines[index].strip() or indentation(lines[index]) > indent
    ):
        index += 1
    return index


def rst_toctrees(text: str) -> list[Toctree]:
    """Los `toctree` de un documento reStructuredText, sin los literales."""
    lines = text.splitlines()
    toctrees: list[Toctree] = []
    index = 0
    while index < len(lines):
        line = lines[index]
        directive = RST_TOCTREE.match(line)
        literal = RST_LITERAL_DIRECTIVE.match(line) or (
            line.rstrip().endswith("::") and not line.lstrip().startswith("..")
        )
        if not directive and not literal:
            index += 1
            continue
        end = indented_block_end(lines, index + 1, indentation(line))
        if directive:
            toctree = Toctree()
            for number in range(index + 1, end):
                add_line(toctree, lines[number].strip(), number + 1)
            toctrees.append(toctree)
        index = end
    return toctrees


def docname(path: Path, root: Path, suffixes: tuple[str, ...]) -> str | None:
    """Nombre de documento de Sphinx: ruta relativa sin sufijo, o None."""
    if path.suffix not in suffixes:
        return None
    return path.relative_to(root).with_suffix("").as_posix()


def target_of(entry: str) -> str | None:
    """Destino documental de una entrada; None si no nombra un documento."""
    explicit = EXPLICIT_TITLE.match(entry)
    target = explicit.group("target").strip() if explicit else entry
    if target == "self" or EXTERNAL.match(target):
        return None
    return target


def absolute_name(current: str, target: str, suffixes: tuple[str, ...]) -> str:
    """Nombre de documento absoluto de un destino relativo al documento actual."""
    for suffix in suffixes:
        if target.endswith(suffix):
            target = target[: -len(suffix)]
            break
    if target.startswith("/"):
        return str(PurePosixPath(target.lstrip("/")))
    base = PurePosixPath(current).parent
    parts: list[str] = []
    for part in (base / target).parts:
        if part == "..":
            if parts:
                parts.pop()
        elif part != ".":
            parts.append(part)
    return "/".join(parts)


@dataclass
class Documentation:
    """Población de documentos de una raíz: nombre de documento y contenido."""

    root: Path
    suffixes: tuple[str, ...]
    texts: dict[str, str]
    files: dict[str, Path]

    def toctrees(self, name: str) -> list[Toctree]:
        """Los `toctree` del documento."""
        return rst_toctrees(self.texts[name])

    def resolve(self, current: str, toctree: Toctree, entry: str) -> list[str] | None:
        """Documentos que nombra una entrada; vacío si está rota; None si no aplica."""
        target = target_of(entry)
        if target is None:
            return None
        name = absolute_name(current, target, self.suffixes)
        if toctree.glob and GLOB_CHARACTERS.search(target):
            return sorted(
                other
                for other in self.texts
                if other != current and fnmatchcase(other, name)
            )
        return [name] if name in self.texts else []

    def is_declared_orphan(self, name: str) -> bool:
        """True si el documento declara que es huérfano a propósito."""
        text = self.texts[name]
        first = next((line for line in text.splitlines() if line.strip()), "")
        return bool(RST_ORPHAN.match(first.strip()))


def load(root: Path, suffixes: tuple[str, ...], excludes: list[str]) -> Documentation:
    """Lee la población de la raíz, sin los patrones excluidos."""
    texts: dict[str, str] = {}
    files: dict[str, Path] = {}
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        relative = path.relative_to(root).as_posix()
        if any(fnmatchcase(relative, pattern) for pattern in excludes):
            continue
        name = docname(path, root, suffixes)
        if name is not None:
            texts[name] = path.read_text(encoding="utf-8", errors="replace")
            files[name] = path
    return Documentation(root, suffixes, texts, files)


def broken_entries(
    documentation: Documentation, name: str
) -> tuple[list[str], set[str]]:
    """Entradas rotas de un documento y documentos que alcanza."""
    broken: list[str] = []
    reached: set[str] = set()
    relative = documentation.files[name].relative_to(documentation.root).as_posix()
    for toctree in documentation.toctrees(name):
        for number, entry in toctree.entries:
            targets = documentation.resolve(name, toctree, entry)
            if targets is None:
                continue
            if not targets:
                broken.append(f"{relative}:{number}: {entry}")
            reached.update(targets)
    return broken, reached


def check(documentation: Documentation, root_document: str) -> Report:
    """Recorre la navegación desde el documento raíz y clasifica la población."""
    report = Report(population=len(documentation.texts))
    seen = {root_document}
    pending = [root_document]
    while pending:
        broken, reached = broken_entries(documentation, pending.pop())
        report.broken.extend(broken)
        for name in sorted(reached - seen):
            seen.add(name)
            pending.append(name)
    report.reachable = len(seen)
    for name in sorted(set(documentation.texts) - seen):
        report.broken.extend(broken_entries(documentation, name)[0])
        relative = documentation.files[name].relative_to(documentation.root)
        if documentation.is_declared_orphan(name):
            report.declared_orphans.append(relative.as_posix())
        else:
            report.orphans.append(relative.as_posix())
    return report


def print_report(report: Report) -> None:
    """Escribe los defectos y el alcance medido."""
    for row in report.broken:
        print(f"BROKEN  {row}")
    for row in report.orphans:
        print(f"ORPHAN  {row}")
    for row in report.declared_orphans:
        print(f"DECLARED ORPHAN  {row}")
    print(
        f"toctree: {len(report.broken)} broken entries, {len(report.orphans)} "
        f"orphans, {len(report.declared_orphans)} declared orphans; "
        f"{report.reachable} reachable of {report.population} documents"
    )


def main(arguments: list[str] | None = None) -> int:
    """Comprueba la navegación de la raíz indicada y devuelve 0, 1 o 2."""
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--root-document", default="index")
    parser.add_argument("--suffix", action="append", dest="suffixes")
    parser.add_argument("--exclude", action="append", default=[])
    options = parser.parse_args(arguments)
    suffixes = tuple(options.suffixes or DEFAULT_SUFFIXES)
    if not options.root.is_dir():
        print(f"REFUSED: documentation root not found: {options.root}")
        return REFUSED
    documentation = load(options.root, suffixes, options.exclude)
    if not documentation.texts:
        print(f"REFUSED: empty population under {options.root}")
        return REFUSED
    if options.root_document not in documentation.texts:
        print(f"REFUSED: root document not found: {options.root_document}")
        return REFUSED
    report = check(documentation, options.root_document)
    print_report(report)
    return FAIL if report.broken or report.orphans else PASS


if __name__ == "__main__":
    sys.exit(main())
