"""Estructura de un documento, común a Markdown y reStructuredText.

Es la representación intermedia que producen los lectores de formato
(`markdown_reader.py`, `rst_reader.py`) y que consumen los extractores de
artefactos (`tools/requirements/requirements_sources.py`) y el verificador de
enlaces (`check_links.py`). Contiene solo lo que esos consumidores necesitan:
título, metadatos, encabezados, listas, tablas, secciones generadas entre
marcas, referencias, anclas, etiquetas y términos. No es un modelo del
producto ni un árbol documental general: lo que no está aquí no se interpreta,
y quien lo necesite debe ampliarlo con pruebas en los dos formatos.

El texto en línea se conserva de dos formas: `source`, el texto en su formato
de origen (lo que un generador del mismo formato reproduce tal cual), y
`segments`, una secuencia neutral (texto, literal, negrita, cursiva,
referencia) con la que se compara el contenido entre formatos (`plain`) y se
convierte de un formato a otro al generar una vista.
"""

import re
from dataclasses import dataclass, field
from pathlib import Path

MARKDOWN = "markdown"
RST = "rst"
FORMATS = (MARKDOWN, RST)

TEXT = "text"
LITERAL = "literal"
STRONG = "strong"
EMPHASIS = "emphasis"
REFERENCE = "reference"
WHITESPACE = re.compile(r"\s+")


class InterpretationError(Exception):
    """El lector no pudo interpretar un documento: no hay veredicto posible."""


@dataclass(frozen=True, slots=True)
class Segment:
    """Fragmento de texto en línea con su clase y, si es referencia, su destino."""

    kind: str
    text: str
    target: str = ""


@dataclass(frozen=True, slots=True)
class Inline:
    """Texto en línea: original en su formato y segmentos neutrales."""

    source: str
    segments: tuple[Segment, ...]
    format: str

    @property
    def plain(self) -> str:
        """Texto sin marcas, con los espacios normalizados."""
        return WHITESPACE.sub(" ", "".join(s.text for s in self.segments)).strip()

    def leading(self) -> list[Segment]:
        """Segmentos sin los de solo espacios."""
        return [s for s in self.segments if s.kind != TEXT or s.text.strip()]


def plain_inline(text: str, format: str = MARKDOWN) -> Inline:
    """Texto sin marcas (para celdas calculadas, no leídas)."""
    return Inline(text, (Segment(TEXT, text),), format)


@dataclass(frozen=True, slots=True)
class ListItem:
    """Elemento de una lista: su número (si es numerada) y su primer párrafo."""

    number: int | None
    content: Inline
    line: int


@dataclass(frozen=True, slots=True)
class ItemList:
    """Lista de primer nivel de una sección."""

    ordered: bool
    items: tuple[ListItem, ...]
    section: str | None
    line: int


@dataclass(frozen=True, slots=True)
class Table:
    """Tabla: filas de encabezado y de datos; `malformed` si no son uniformes."""

    header: tuple[tuple[Inline, ...], ...]
    rows: tuple[tuple[Inline, ...], ...]
    section: str | None
    region: str | None
    line: int
    malformed: bool = False

    def cells(self) -> list[list[str]]:
        """Texto sin marcas de las celdas de las filas de datos."""
        return [[cell.plain for cell in row] for row in self.rows]


@dataclass(frozen=True, slots=True)
class Heading:
    """Encabezado con su nivel (1 = título del documento)."""

    level: int
    title: Inline
    line: int


@dataclass(frozen=True, slots=True)
class Reference:
    """Referencia a otro documento o lugar.

    `kind`: `path` (enlace por ruta, con ancla opcional), `doc` (`:doc:`),
    `ref` (`:ref:`, una etiqueta), `term` (`:term:`) o `external`.
    """

    kind: str
    target: str
    line: int


@dataclass
class DocumentStructure:
    """Lo que los consumidores necesitan de un documento, sin su formato."""

    path: Path
    format: str
    text: str
    title: Inline | None = None
    fields: dict[str, Inline] = field(default_factory=dict)
    headings: list[Heading] = field(default_factory=list)
    lists: list[ItemList] = field(default_factory=list)
    tables: list[Table] = field(default_factory=list)
    regions: dict[str, list[Table]] = field(default_factory=dict)
    references: list[Reference] = field(default_factory=list)
    anchors: set[str] = field(default_factory=set)
    labels: list[str] = field(default_factory=list)
    terms: set[str] = field(default_factory=set)
    strong: set[str] = field(default_factory=set)

    def section_lists(self, title: str, *, ordered: bool) -> list[ListItem]:
        """Elementos de las listas de una sección de segundo nivel."""
        return [
            item
            for block in self.lists
            if block.section == title and block.ordered == ordered
            for item in block.items
        ]

    def has_section(self, title: str) -> bool:
        """Indica si existe una sección de segundo nivel con ese título."""
        return any(h.level == 2 and h.title.plain == title for h in self.headings)

    def rows(self, *, excluding: str | None = None) -> list[tuple[Inline, ...]]:
        """Filas de datos de todas las tablas, salvo las de una sección."""
        return [
            row
            for table in self.tables
            if excluding is None or table.section != excluding
            for row in table.rows
        ]


MARKDOWN_SEGMENT = re.compile(
    r"(?P<code>`+)(?P<code_text>.+?)(?P=code)"
    r"|\[(?P<link_text>[^\]]*)\]\((?P<link_target>[^)]*)\)"
    r"|\*\*(?P<strong>.+?)\*\*"
    r"|(?<![\w*])\*(?P<emphasis>[^*\s][^*]*?)\*(?![\w*])"
)
# CommonMark: toda puntuación ASCII puede escaparse con una barra invertida.
MARKDOWN_ESCAPE = re.compile(r"\\([!-/:-@\[-`{-~])")


def _code_span(text: str) -> str:
    """Contenido de un código en línea con la regla de CommonMark.

    Se quita un espacio de cada extremo solo si hay espacio en los dos y el
    contenido no es todo espacios; los demás espacios se conservan.
    """
    if len(text) > 1 and text[0] == text[-1] == " " and text.strip():
        return text[1:-1]
    return text


def markdown_inline(text: str) -> Inline:
    """Segmentos del texto en línea de Markdown (código, enlace, negrita, cursiva)."""
    segments: list[Segment] = []
    position = 0
    for match in MARKDOWN_SEGMENT.finditer(text):
        if match.start() > position:
            segments.append(
                Segment(
                    TEXT, MARKDOWN_ESCAPE.sub(r"\1", text[position : match.start()])
                )
            )
        if match.group("code") is not None:
            segments.append(Segment(LITERAL, _code_span(match.group("code_text"))))
        elif match.group("link_text") is not None:
            segments.append(
                Segment(
                    REFERENCE,
                    markdown_inline(match.group("link_text")).plain,
                    match.group("link_target"),
                )
            )
        elif match.group("strong") is not None:
            segments.append(
                Segment(STRONG, markdown_inline(match.group("strong")).plain)
            )
        else:
            segments.append(
                Segment(EMPHASIS, markdown_inline(match.group("emphasis")).plain)
            )
        position = match.end()
    if position < len(text):
        segments.append(Segment(TEXT, MARKDOWN_ESCAPE.sub(r"\1", text[position:])))
    return Inline(text, tuple(segments), MARKDOWN)


INLINE_LINK = re.compile(r"\[([^\]]*)\]\([^)]*\)")
RST_ROLE = re.compile(r":[\w-]+:`(?:([^`<]*?)\s*<[^`>]*>|([^`]*))`")
RST_HYPERLINK = re.compile(r"`([^`<]*?)\s*<[^`>]*>`__?")
RST_SPECIAL = re.compile(r"([\\*`|_])")


def without_links(inline: Inline) -> str:
    """Texto original con las referencias reducidas a su texto."""
    if inline.format == MARKDOWN:
        return INLINE_LINK.sub(r"\1", inline.source)
    text = RST_ROLE.sub(lambda m: m.group(1) or m.group(2), inline.source)
    return RST_HYPERLINK.sub(r"\1", text)


def render_markdown(inline: Inline) -> str:
    """Texto en línea en Markdown, sin enlaces."""
    if inline.format == MARKDOWN:
        return without_links(inline)
    parts: list[str] = []
    for segment in inline.segments:
        if segment.kind == LITERAL:
            parts.append(f"`{segment.text}`")
        elif segment.kind == STRONG:
            parts.append(f"**{segment.text}**")
        elif segment.kind == EMPHASIS:
            parts.append(f"*{segment.text}*")
        else:
            parts.append(segment.text)
    return WHITESPACE.sub(" ", "".join(parts)).strip()


def render_rst(inline: Inline) -> str:
    """Texto en línea en reStructuredText, sin referencias."""
    if inline.format == RST:
        return WHITESPACE.sub(" ", without_links(inline)).strip()
    parts: list[str] = []
    for segment in inline.segments:
        if segment.kind == LITERAL:
            parts.append(f"``{segment.text}``")
        elif segment.kind == STRONG:
            parts.append(f"**{segment.text}**")
        elif segment.kind == EMPHASIS:
            parts.append(f"*{segment.text}*")
        else:
            parts.append(RST_SPECIAL.sub(r"\\\1", segment.text))
    return WHITESPACE.sub(" ", "".join(parts)).strip()


def render_inline(inline: Inline, format: str) -> str:
    """Texto en línea en el formato pedido, sin enlaces."""
    return render_rst(inline) if format == RST else render_markdown(inline)
