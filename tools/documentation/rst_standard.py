"""Condiciones del estándar RST que se pueden comprobar sobre el texto.

Módulo de apoyo de `check_links.py` (gate `docs`): comprueba en cada
documento propio en RST las condiciones del estándar de representación RST
(`standards/rst-representation`, §16) que admiten un criterio automático
válido. Las demás se verifican por revisión o por la comparación de la
conversión (`compare_conversion.py`), y así lo registra el modelo de
verificación:

- **R1** (§3): un solo título, con `=` encima y debajo; secciones con `-`
  debajo, subsecciones con `~`, cuarto nivel con `^`; solo el título lleva
  línea encima. Los niveles los da el árbol de docutils (que ya rechaza los
  incoherentes); el carácter, el texto fuente en la línea del subrayado.
- **R2** (§4), parte automática: si el documento tiene lista de campos de
  metadatos, empieza en la primera línea tras el título; no hay `.. meta::`.
  Qué campos exige cada familia es revisión (la familia no consta en el
  documento).
- **R3** (§5), parte automática: hay una etiqueta `.. _x:` antes del título.
  Que no cambie al mover el documento es revisión (comparación de etiquetas
  antes y después del movimiento).
- **R6** (§8), parte automática: toda tabla de una sección generada (entre
  marcas, leída por un verificador o un generador) es `list-table`. Las tablas
  de catálogo fuera de marcas se verifican por equivalencia al convertir.
- **R15** (§8): ninguna tabla de rejilla (`+---+`) fuera de bloques literales.

Las líneas de bloques literales (`code-block`, `mermaid`, `literalinclude`,
`parsed-literal` y párrafos terminados en `::`) no se examinan: las plantillas
muestran RST de ejemplo dentro de ellos (§11).
"""

import re

from tools.documentation.document_structure import DocumentStructure

ADORNMENTS = {1: "=", 2: "-", 3: "~", 4: "^"}
LITERAL_DIRECTIVE = re.compile(
    r"^(\s*)\.\. (code-block|sourcecode|code|mermaid|parsed-literal|literalinclude)::"
)
LABEL = re.compile(r"^\.\. _[^:]+:\s*$")
FIELD = re.compile(r"^:[^:\s][^:]*:")
GRID_BORDER = re.compile(r"^\s*\+(?:[-=]+\+)+\s*$")
META = re.compile(r"^\s*\.\. meta::")
LIST_TABLE = re.compile(r"^\s*\.\. list-table::")


def literal_lines(lines: list[str]) -> set[int]:
    """Índices (desde 0) de las líneas que pertenecen a bloques literales."""
    found: set[int] = set()
    index = 0
    while index < len(lines):
        line = lines[index]
        directive = LITERAL_DIRECTIVE.match(line)
        marker = line.rstrip().endswith("::") and not line.lstrip().startswith("..")
        if not directive and not marker:
            index += 1
            continue
        indent = len(line) - len(line.lstrip())
        index += 1
        while index < len(lines):
            current = lines[index]
            if current.strip() and len(current) - len(current.lstrip()) <= indent:
                break
            found.add(index)
            index += 1
    return found


def _r1(document: DocumentStructure, lines: list[str]) -> list[str]:
    """Forma de los encabezados."""
    found = []
    titles = [h for h in document.headings if h.level == 1]
    if len(titles) != 1:
        found.append(f"R1 {len(titles)} document titles (one expected)")
    for heading in document.headings:
        if heading.line < 2 or heading.line > len(lines):
            found.append(f"R1 heading {heading.title.plain!r} without a source line")
            continue
        underline = lines[heading.line - 1].strip()
        if not re.fullmatch(r"([!-/:-@\[-`{-~])\1*", underline):
            continue  # encabezado de un archivo incluido: otra numeración
        over = lines[heading.line - 3].strip() if heading.line >= 3 else ""
        expected = ADORNMENTS.get(heading.level)
        has_overline = bool(over) and set(over) == {underline[:1]}
        wrong = (
            expected is None
            or set(underline) != {expected}
            or has_overline != (heading.level == 1)
        )
        if wrong:
            form = f"{'overline and ' if heading.level == 1 else ''}{expected!r}"
            found.append(
                f"{heading.line}: R1 level-{heading.level} heading"
                f" {heading.title.plain!r} must use {form}"
            )
    return found


def _title_index(document: DocumentStructure) -> int | None:
    """Índice (desde 0) de la línea encima del título, o None."""
    titles = [h for h in document.headings if h.level == 1]
    return titles[0].line - 3 if titles and titles[0].line >= 3 else None


def _r2(document: DocumentStructure, lines: list[str], literal: set[int]) -> list[str]:
    """Metadatos tras el título y sin `meta`."""
    found = [
        f"{number + 1}: R2 '.. meta::' is not used (metadata are fields)"
        for number, line in enumerate(lines)
        if number not in literal and META.match(line)
    ]
    start = _title_index(document)
    if document.fields and start is not None:
        following = [line for line in lines[start + 3 :] if line.strip()]
        if not following or not FIELD.match(following[0]):
            found.append("R2 metadata fields must follow the title immediately")
    return found


def _r3(document: DocumentStructure, lines: list[str]) -> list[str]:
    """Etiqueta del documento antes del título."""
    start = _title_index(document)
    if start is None:
        return []
    before = [line for line in lines[:start] if line.strip()]
    if not any(LABEL.match(line) for line in before):
        return ["R3 no document label before the title"]
    return []


def _r6(document: DocumentStructure, lines: list[str], literal: set[int]) -> list[str]:
    """Las tablas de las secciones generadas son `list-table`."""
    found = []
    for name, tables in sorted(document.regions.items()):
        start = next(
            (i for i, line in enumerate(lines) if line.strip() == f".. {name}:start"),
            None,
        )
        end = next(
            (i for i, line in enumerate(lines) if line.strip() == f".. {name}:end"),
            None,
        )
        if start is None or end is None:
            continue
        directives = sum(
            1
            for i in range(start, end)
            if i not in literal and LIST_TABLE.match(lines[i])
        )
        if directives != len(tables):
            found.append(
                f"{start + 1}: R6 generated section {name}: {len(tables)} tables,"
                f" {directives} list-table"
            )
    return found


def _r15(lines: list[str], literal: set[int]) -> list[str]:
    """Sin tablas de rejilla."""
    return [
        f"{number + 1}: R15 grid table (use list-table)"
        for number, line in enumerate(lines)
        if number not in literal and GRID_BORDER.match(line)
    ][:1]


def standard_problems(document: DocumentStructure) -> list[str]:
    """Incumplimientos de R1, R2, R3, R6 y R15 de un documento RST."""
    if document.format != "rst":
        return []
    lines = document.text.split("\n")
    literal = literal_lines(lines)
    return [
        *_r1(document, lines),
        *_r2(document, lines, literal),
        *_r3(document, lines),
        *_r6(document, lines, literal),
        *_r15(lines, literal),
    ]
