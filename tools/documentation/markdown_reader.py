r"""Lector de Markdown: interpreta un documento y produce su estructura común.

Interpreta el subconjunto de Markdown que fija el contrato del verificador del
modelo de requisitos, con su misma semántica (instrucción 1.2.1, §63 y §65):

- Encabezados ATX (`#` a `######`) en la columna 0, fuera de bloques de código;
  el primero de nivel 1 es el título.
- Metadatos: los elementos `- **Nombre:** valor` de la lista que sigue al
  título, antes del primer encabezado de nivel 2.
- Listas de primer nivel (`- ` y `N. ` en la columna 0). El contenido de un
  elemento es su primer párrafo: la línea del marcador y las líneas sangradas
  que lo continúan sin abrir una lista anidada.
- Tablas: líneas consecutivas que empiezan por `|` en la columna 0. Si la
  segunda es un separador (`|---|`), la primera es el encabezado; si no, todas
  son filas de datos. Las barras escapadas (`\|`) no separan celdas. Como en
  las tablas de GitHub, una tabla cuyo separador no tiene tantas celdas como
  su encabezado no es válida (`malformed`); una fila con celdas de menos o de
  más sí lo es, y se conserva tal cual (el verificador leía así las filas).
- Secciones generadas: las tablas entre `<!-- nombre:start -->` y
  `<!-- nombre:end -->`. Una marca sin su pareja no abre ninguna región (el
  consumidor informa de que faltan las marcas); una marca de inicio repetida o
  anidada es un error de interpretación.
- Referencias: enlaces `[texto](destino)` fuera de bloques de código; anclas de
  los encabezados con las reglas de GitHub (`anchors.py`).
- Etiquetas: las líneas `(etiqueta)=` de MyST (destinos explícitos). Durante una
  conversión por lotes, el convertidor las pone ante los encabezados de un
  documento Markdown que cita un documento ya convertido a RST
  (`convert_markdown.py`); `check_links.py` las cuenta como las de RST.

No interpreta Markdown completo (CommonMark o MyST): la construcción con
Sphinx es la que interpreta lo que se publica.
"""

import re
from pathlib import Path

from tools.documentation.anchors import CODE_BLOCK, anchors_of
from tools.documentation.document_structure import (
    MARKDOWN,
    DocumentStructure,
    Heading,
    InterpretationError,
    ItemList,
    ListItem,
    Reference,
    Table,
    markdown_inline,
)

HEADING = re.compile(r"^(#{1,6}) (.+)$")
FENCE = re.compile(r"^\s*(```|~~~)")
BULLET = re.compile(r"^- (.*)$")
ORDERED = re.compile(r"^(\d+)\. (.*)$")
FIELD = re.compile(r"^\*\*([^*:]+):\*\*\s*(.*)$")
MARKER = re.compile(r"^<!-- ([\w-]+):(start|end) -->\s*$")
LABEL = re.compile(r"^\(([^()\s]+)\)=\s*$")
SEPARATOR = re.compile(r"^\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)*\|?\s*$")
LINK = re.compile(r"\]\(([^)\s]+)\)")
STRONG = re.compile(r"\*\*([^*\n]+?)\*\*")
CELL_SPLIT = re.compile(r"(?<!\\)\|")


def split_cells(line: str) -> list[str]:
    """Celdas de una fila de tabla, sin las barras de los extremos."""
    body = line.strip()
    body = body[1:] if body.startswith("|") else body
    body = body[:-1] if body.endswith("|") and not body.endswith("\\|") else body
    # Como en GFM, `\|` es una barra de la celda, también dentro de código.
    return [cell.strip().replace("\\|", "|") for cell in CELL_SPLIT.split(body)]


class _Builder:
    """Recorre las líneas una vez y acumula la estructura."""

    def __init__(self, path: Path, text: str) -> None:
        self.document = DocumentStructure(path=path, format=MARKDOWN, text=text)
        self.section: str | None = None
        self.region: str | None = None
        self.list_lines: list[tuple[int, str]] = []
        self.list_ordered = False
        self.table_lines: list[tuple[int, str]] = []
        self.header_fields_open = False
        self.blank_line = False
        self.item_closed = False

    def flush_list(self) -> None:
        """Cierra la lista en curso."""
        if not self.list_lines:
            return
        items: list[ListItem] = []
        for number, line in self.list_lines:
            if self.list_ordered:
                match = ORDERED.match(line.split("\n", 1)[0])
                assert match is not None
                value: int | None = int(match.group(1))
                content = line[match.end(1) + 2 :]
            else:
                value, content = None, line[2:]
            items.append(ListItem(value, markdown_inline(content.strip()), number))
        block = ItemList(
            self.list_ordered, tuple(items), self.section, self.list_lines[0][0]
        )
        self.document.lists.append(block)
        if self.header_fields_open and not self.list_ordered:
            for item in items:
                match = FIELD.match(item.content.source)
                if match:
                    self.document.fields.setdefault(
                        match.group(1).strip(), markdown_inline(match.group(2))
                    )
        self.header_fields_open = False
        self.list_lines = []

    def flush_table(self) -> None:
        """Cierra la tabla en curso."""
        if not self.table_lines:
            return
        lines = [line for _, line in self.table_lines]
        header: list[list[str]] = []
        body = lines
        malformed = False
        if len(lines) > 1 and SEPARATOR.match(lines[1]):
            header, body = [split_cells(lines[0])], lines[2:]
            malformed = len(split_cells(lines[1])) != len(header[0])
        rows = [split_cells(line) for line in body]
        table = Table(
            header=tuple(tuple(markdown_inline(c) for c in row) for row in header),
            rows=tuple(tuple(markdown_inline(c) for c in row) for row in rows),
            section=self.section,
            region=self.region,
            line=self.table_lines[0][0],
            malformed=malformed,
        )
        self.document.tables.append(table)
        if self.region is not None:
            self.document.regions[self.region].append(table)
        self.table_lines = []

    def marker(self, number: int, name: str, edge: str) -> None:
        """Abre o cierra una sección generada."""
        self.flush_list()
        self.flush_table()
        if edge == "start":
            if self.region is not None or name in self.document.regions:
                raise InterpretationError(
                    f"{self.document.path}:{number}: marker {name}:start repeated"
                    " or nested"
                )
            self.document.regions[name] = []
            self.region = name
        elif self.region == name:
            self.region = None

    def heading(self, number: int, level: int, title: str) -> None:
        """Registra un encabezado y la sección de segundo nivel en curso."""
        self.flush_list()
        self.flush_table()
        inline = markdown_inline(title.strip())
        self.document.headings.append(Heading(level, inline, number))
        if level == 1 and self.document.title is None:
            self.document.title = inline
            self.header_fields_open = True
        if level == 2:
            self.section = inline.plain
            self.header_fields_open = False

    def line(self, number: int, line: str) -> None:
        """Interpreta una línea fuera de un bloque de código."""
        if not self.label(line):
            self.interpret(number, line)
        self.blank_line = not line.strip()

    def interpret(self, number: int, line: str) -> None:
        """Clasifica una línea y la acumula donde corresponde."""
        marker = MARKER.match(line)
        heading = HEADING.match(line)
        if marker:
            self.marker(number, marker.group(1), marker.group(2))
        elif heading:
            self.heading(number, len(heading.group(1)), heading.group(2))
        elif line.startswith("|"):
            self.flush_list()
            self.table_lines.append((number, line))
        elif BULLET.match(line) or ORDERED.match(line):
            self.flush_table()
            ordered = ORDERED.match(line) is not None
            if self.list_lines and ordered != self.list_ordered:
                self.flush_list()
            self.list_ordered = ordered
            self.list_lines.append((number, line))
            self.item_closed = False
        elif line.strip() and line[0] in " \t" and self.list_lines:
            self.continue_item(line)
        else:
            self.flush_table()
            if line.strip():
                self.flush_list()

    def label(self, line: str) -> bool:
        """Etiqueta `(x)=` de MyST: se registra y cierra lo que estaba abierto."""
        match = LABEL.match(line)
        if match:
            self.flush_list()
            self.flush_table()
            self.document.labels.append(match.group(1))
        return match is not None

    def continue_item(self, line: str) -> None:
        """Una línea sangrada continúa el primer párrafo del último elemento."""
        stripped = line.strip()
        nested = BULLET.match(stripped) or ORDERED.match(stripped)
        if nested or self.blank_line:
            self.item_closed = True
        if not self.item_closed:
            number, item = self.list_lines[-1]
            self.list_lines[-1] = (number, f"{item} {stripped}")

    def finish(self) -> DocumentStructure:
        """Cierra lo pendiente y comprueba las marcas."""
        self.flush_list()
        self.flush_table()
        if self.region is not None:
            del self.document.regions[self.region]
        return self.document


def read_markdown(text: str, path: Path) -> DocumentStructure:
    """Estructura de un documento Markdown."""
    builder = _Builder(path, text)
    fenced = False
    for number, line in enumerate(text.splitlines(), start=1):
        if FENCE.match(line):
            builder.flush_list()
            builder.flush_table()
            fenced = not fenced
            continue
        if not fenced:
            builder.line(number, line)
    document = builder.finish()
    without_code = CODE_BLOCK.sub(lambda m: "\n" * m.group(0).count("\n"), text)
    for number, line in enumerate(without_code.splitlines(), start=1):
        for target in LINK.findall(line):
            external = target.startswith(("http://", "https://", "mailto:"))
            kind = "external" if external else "path"
            document.references.append(Reference(kind, target, number))
    document.anchors = anchors_of(text) | set(document.labels)
    # La negrita dentro de un bloque de código no es negrita.
    document.strong = set(STRONG.findall(without_code))
    return document
