"""Lector de reStructuredText: interpreta un documento con docutils.

Produce la misma estructura común que el lector de Markdown
(`document_structure.py`) a partir del árbol de docutils, no de expresiones
regulares sobre el texto. Las construcciones son las del estándar de
representación RST (`docs/source/standards/rst-representation.md`):

- Título: la sección de primer nivel; secciones y subsecciones, anidadas.
- Metadatos: la lista de campos inmediatamente después del título (§4).
- Listas: las listas numeradas y de viñetas que son hijas directas de una
  sección (§7). El contenido de un elemento es su primer párrafo.
- Tablas: `list-table` y cualquier otra tabla de docutils (§8).
- Secciones generadas: las tablas entre los comentarios `.. nombre:start` y
  `.. nombre:end` (§14). Una marca sin su pareja no abre ninguna región; una
  marca de inicio repetida o anidada es un error de interpretación.
- Referencias: `:ref:`, `:doc:`, `:term:` y `:download:` (§6), y enlaces con
  URI.
- Etiquetas: los destinos explícitos `.. _etiqueta:` sin URI (§5).
- Términos: los de la directiva `glossary` (§12).
- Inclusiones: `.. include::` se resuelve con docutils (§9); el contenido
  incluido forma parte del documento.

**Límite declarado (§66 de la instrucción 1.2.1):** las extensiones de Sphinx
(`toctree`, `glossary`, `code-block`, `literalinclude`, `mermaid`, `only`) y
sus roles (`ref`, `doc`, `term`, `download`) se registran aquí como sustitutos
mínimos que conservan la información que los consumidores necesitan (el rol
y su destino, los términos), sin resolverla: que una etiqueta o un documento existan lo
comprueba `check_links.py` sobre la población, y la construcción real de
Sphinx con `-W`. Cualquier otra directiva o rol desconocido, y todo aviso o
error de docutils, es un error de interpretación: el documento no se da por
leído.

El registro de sustitutos es temporal: se restaura al terminar cada lectura,
también si la lectura falla.

Procedencia: implementación propia del patrón de Sphinx
`sphinx.util.docutils.docutils_namespace` (Sphinx `035a07c`,
`sphinx/util/docutils.py`, líneas 101 a 114; licencia BSD-2-Clause). No se
copia código: se toma la idea de guardar y restaurar los registros locales de
directivas y roles de docutils. Límites: restaura solo esos dos registros (no
registra nodos, a diferencia de Sphinx); los registros son estado global del
proceso y no son API pública de docutils, por lo que la lectura no es segura
entre hilos y depende de que docutils conserve `_directives` y `_roles`.
Pruebas: `tests/tools/documentation/test_document_readers.py` (restauración
tras una lectura válida y tras un fallo del analizador).
"""

import io
from collections.abc import Iterator, Sequence
from contextlib import contextmanager
from pathlib import Path
from typing import Any, ClassVar, cast

from docutils import nodes
from docutils.core import publish_doctree
from docutils.parsers.rst import Directive, directives, roles
from docutils.parsers.rst.directives.body import CodeBlock
from docutils.utils import unescape

from tools.documentation.document_structure import (
    EMPHASIS,
    LITERAL,
    REFERENCE,
    RST,
    STRONG,
    TEXT,
    DocumentStructure,
    Heading,
    Inline,
    InterpretationError,
    ItemList,
    ListItem,
    Reference,
    Segment,
    Table,
)

CROSS_REFERENCE_ROLES = ("ref", "doc", "term", "download")
SETTINGS: dict[str, Any] = {
    "_disable_config": True,
    "doctitle_xform": False,
    "docinfo_xform": False,
    "sectsubtitle_xform": False,
    "file_insertion_enabled": True,
    "raw_enabled": False,
    "report_level": 2,
    "halt_level": 5,
    "syntax_highlight": "none",
    "language_code": "en",
    "input_encoding": "utf-8",
}


def _cross_reference(
    name: str,
    rawtext: str,
    text: str,
    _lineno: int,
    _inliner: object,
    _options: dict[str, Any] | None = None,
    _content: Sequence[str] = (),
) -> tuple[list[nodes.Node], list[nodes.system_message]]:
    """Rol de Sphinx: conserva el tipo y el destino; el texto visible es el título."""
    value = unescape(text)
    title, target = value, value
    if value.endswith(">") and "<" in value:
        title, target = (part.strip() for part in value[:-1].rsplit("<", 1))
    node = nodes.inline(rawtext, title or target, reftype=name, reftarget=target)
    return [node], []


class _Stub(Directive):
    """Directiva de Sphinx que no aporta estructura: se acepta y se descarta."""

    has_content = True
    optional_arguments = 1
    final_argument_whitespace = True
    option_spec: ClassVar[dict[str, Any]] = {}

    def run(self) -> list[nodes.Node]:
        """No produce nodos."""
        return []


class _Toctree(_Stub):
    """`toctree`: la navegación la comprueban `check_toctree.py` y Sphinx."""

    option_spec: ClassVar[dict[str, Any]] = {
        name: directives.unchanged
        for name in ("maxdepth", "caption", "hidden", "glob", "titlesonly", "name")
    }


class _Literal(_Stub):
    """`mermaid` y `literalinclude`: contenido literal sin estructura que leer."""

    option_spec: ClassVar[dict[str, Any]] = {
        name: directives.unchanged
        for name in ("lines", "pyobject", "language", "caption", "align", "zoom")
    }


class _Only(Directive):
    """`only`: su contenido se interpreta como el resto del documento."""

    has_content = True
    required_arguments = 1
    final_argument_whitespace = True

    def run(self) -> list[nodes.Node]:
        """Interpreta el contenido."""
        container = nodes.container()
        self.state.nested_parse(self.content, self.content_offset, container)
        return list(container.children)


class _Glossary(Directive):
    """`glossary`: una lista de definiciones cuyos términos se registran."""

    has_content = True
    option_spec: ClassVar[dict[str, Any]] = {"sorted": directives.flag}

    def run(self) -> list[nodes.Node]:
        """Interpreta el contenido como lista de definiciones."""
        container = nodes.container(classes=["glossary"])
        self.state.nested_parse(self.content, self.content_offset, container)
        return [container]


DIRECTIVES: dict[str, type[Directive]] = {
    "toctree": _Toctree,
    "glossary": _Glossary,
    "code-block": CodeBlock,
    "sourcecode": CodeBlock,
    "literalinclude": _Literal,
    "mermaid": _Literal,
    "only": _Only,
}


@contextmanager
def sphinx_namespace() -> Iterator[None]:
    """Registra los sustitutos de Sphinx y restaura el registro al terminar."""
    # Los registros locales de docutils no son API pública: Sphinx los guarda y
    # los restaura igual (sphinx.util.docutils.docutils_namespace).
    local_directives: dict[str, Any] = getattr(directives, "_directives")  # noqa: B009
    local_roles: dict[str, Any] = getattr(roles, "_roles")  # noqa: B009
    saved_directives = dict(local_directives)
    saved_roles = dict(local_roles)
    try:
        for name, directive in DIRECTIVES.items():
            directives.register_directive(name, directive)
        for name in CROSS_REFERENCE_ROLES:
            roles.register_local_role(name, cast(Any, _cross_reference))
        yield
    finally:
        local_directives.clear()
        local_directives.update(saved_directives)
        local_roles.clear()
        local_roles.update(saved_roles)


SEGMENT_KINDS: tuple[tuple[type[nodes.Node], str], ...] = (
    (nodes.Text, TEXT),
    (nodes.literal, LITERAL),
    (nodes.strong, STRONG),
    (nodes.emphasis, EMPHASIS),
)


def segment_of(child: nodes.Node) -> Segment | None:
    """Segmento neutral de un nodo en línea, o None si no aporta texto."""
    if isinstance(child, nodes.target):
        return None
    if isinstance(child, nodes.reference):
        target = child.get("refuri") or child.get("refname") or ""
        return Segment(REFERENCE, child.astext(), target)
    if isinstance(child, nodes.inline) and child.get("reftype"):
        return Segment(REFERENCE, child.astext(), child["reftarget"])
    kind = next((k for cls, k in SEGMENT_KINDS if isinstance(child, cls)), TEXT)
    return Segment(kind, child.astext())


def inline_of(element: nodes.Element) -> Inline:
    """Texto en línea de un párrafo, un término o una celda."""
    segments = [s for s in map(segment_of, element.children) if s is not None]
    return Inline(element.rawsource or element.astext(), tuple(segments), RST)


def cell_inline(entry: nodes.Element) -> Inline:
    """Contenido de una celda: sus párrafos unidos."""
    paragraphs = [p for p in entry.children if isinstance(p, nodes.paragraph)]
    if not paragraphs:
        return Inline("", (), RST)
    if len(paragraphs) == 1:
        return inline_of(paragraphs[0])
    parts = [inline_of(p) for p in paragraphs]
    segments: list[Segment] = []
    for index, part in enumerate(parts):
        if index:
            segments.append(Segment(TEXT, " "))
        segments.extend(part.segments)
    return Inline(" ".join(p.source for p in parts), tuple(segments), RST)


def first_paragraph(item: nodes.Element) -> Inline:
    """Primer párrafo de un elemento de lista."""
    for child in item.children:
        if isinstance(child, nodes.paragraph):
            return inline_of(child)
    return Inline("", (), RST)


def line_of(node: nodes.Node) -> int:
    """Línea de un nodo, o 0 si docutils no la conoce."""
    return node.line or (node.parent.line if node.parent is not None else 0) or 0


class _Collector:
    """Recorre el árbol de docutils en orden y llena la estructura común."""

    def __init__(self, document: DocumentStructure) -> None:
        self.document = document
        self.region: str | None = None

    def section_title(self, node: nodes.Node) -> str | None:
        """Título de la sección de segundo nivel que contiene el nodo."""
        sections = []
        parent = node.parent
        while parent is not None:
            if isinstance(parent, nodes.section):
                sections.append(parent)
            parent = parent.parent
        if len(sections) < 2:
            return None
        title = sections[-2].next_node(nodes.title)
        return inline_of(title).plain if title is not None else None

    def level(self, node: nodes.section) -> int:
        """Profundidad de una sección (1 = título del documento)."""
        depth = 0
        parent: nodes.Node | None = node
        while parent is not None:
            depth += isinstance(parent, nodes.section)
            parent = parent.parent
        return depth

    def visit(self, node: nodes.Node) -> None:
        """Interpreta un nodo estructural o, si no lo es, uno en línea."""
        if isinstance(node, nodes.comment):
            self.comment(node)
        elif isinstance(node, nodes.title) and isinstance(node.parent, nodes.section):
            self.title(node)
        elif isinstance(node, nodes.field_list):
            self.fields(node)
        elif isinstance(node, nodes.enumerated_list | nodes.bullet_list):
            self.item_list(node)
        elif isinstance(node, nodes.table):
            self.table(node)
        else:
            self.inline(node)

    def inline(self, node: nodes.Node) -> None:
        """Negritas, términos del glosario y referencias."""
        if isinstance(node, nodes.strong):
            self.document.strong.add(node.astext())
        elif isinstance(node, nodes.term) and _in_glossary(node):
            self.document.terms.add(node.astext().strip())
        elif isinstance(node, nodes.inline) and node.get("reftype"):
            self.document.references.append(
                Reference(node["reftype"], node["reftarget"], line_of(node))
            )
        elif isinstance(node, nodes.reference) and node.get("refuri"):
            uri = node["refuri"]
            external = "://" in uri or uri.startswith("mailto:")
            kind = "external" if external else "path"
            self.document.references.append(Reference(kind, uri, line_of(node)))

    def comment(self, node: nodes.comment) -> None:
        """Marca de sección generada."""
        text = node.astext().strip()
        if not text.endswith((":start", ":end")) or " " in text:
            return
        name, edge = text.rsplit(":", 1)
        location = f"{self.document.path}:{line_of(node)}"
        if edge == "start":
            if self.region is not None or name in self.document.regions:
                raise InterpretationError(
                    f"{location}: marker {name}:start repeated or nested"
                )
            self.document.regions[name] = []
            self.region = name
        elif self.region == name:
            self.region = None

    def title(self, node: nodes.title) -> None:
        """Encabezado de una sección."""
        assert isinstance(node.parent, nodes.section)
        inline = inline_of(node)
        level = self.level(node.parent)
        self.document.headings.append(Heading(level, inline, line_of(node)))
        if level == 1 and self.document.title is None:
            self.document.title = inline
        self.document.anchors.update(node.parent["ids"])

    def fields(self, node: nodes.field_list) -> None:
        """Metadatos: la lista de campos que sigue al título."""
        parent = node.parent
        if not isinstance(parent, nodes.section) or self.level(parent) != 1:
            return
        if self.document.fields:
            return
        for field_node in node.children:
            name = field_node.next_node(nodes.field_name)
            body = field_node.next_node(nodes.field_body)
            if name is None or body is None:
                continue
            # Como en el lector Markdown: el primer párrafo del campo, y un
            # campo repetido conserva el primero.
            self.document.fields.setdefault(
                name.astext().strip(), first_paragraph(body)
            )

    def item_list(self, node: nodes.Element) -> None:
        """Lista hija directa de una sección."""
        if not isinstance(node.parent, nodes.section):
            return
        ordered = isinstance(node, nodes.enumerated_list)
        start = int(node.get("start", 1)) if ordered else 0
        items = tuple(
            ListItem(
                start + index if ordered else None, first_paragraph(item), line_of(item)
            )
            for index, item in enumerate(node.children)
            if isinstance(item, nodes.Element)
        )
        self.document.lists.append(
            ItemList(ordered, items, self.section_title(node), line_of(node))
        )

    def table(self, node: nodes.table) -> None:
        """Tabla con sus filas de encabezado y de datos."""
        group = node.next_node(nodes.tgroup)
        if group is None:
            raise InterpretationError(f"{self.document.path}: table without columns")
        width = int(group.get("cols", 0))
        header: list[tuple[Inline, ...]] = []
        body: list[tuple[Inline, ...]] = []
        for part in group.children:
            if not isinstance(part, nodes.thead | nodes.tbody):
                continue
            rows = [
                tuple(
                    cell_inline(entry)
                    for entry in row.children
                    if isinstance(entry, nodes.Element)
                )
                for row in part.children
                if isinstance(row, nodes.row)
            ]
            (header if isinstance(part, nodes.thead) else body).extend(rows)
        malformed = any(len(row) != width for row in header + body)
        table = Table(
            tuple(header),
            tuple(body),
            self.section_title(node),
            self.region,
            line_of(node),
            malformed,
        )
        self.document.tables.append(table)
        if self.region is not None:
            self.document.regions[self.region].append(table)


def labels_of(tree: nodes.document) -> set[str]:
    """Etiquetas explícitas internas (`.. _etiqueta:`), no destinos con URI."""
    labels = set()
    for name, explicit in tree.nametypes.items():
        identifier = tree.nameids.get(name)
        node = tree.ids.get(identifier) if identifier else None
        if not explicit or node is None:
            continue
        if isinstance(node, nodes.target) and node.get("refuri"):
            continue
        labels.add(name)
    return labels


def _in_glossary(node: nodes.Node) -> bool:
    """Indica si un término pertenece a una directiva `glossary`."""
    parent = node.parent
    while parent is not None:
        if isinstance(parent, nodes.container) and "glossary" in parent["classes"]:
            return True
        parent = parent.parent
    return False


def read_rst(text: str, path: Path) -> DocumentStructure:
    """Estructura de un documento RST; error de interpretación ante cualquier aviso."""
    messages = io.StringIO()
    settings = SETTINGS | {"warning_stream": messages}
    try:
        with sphinx_namespace():
            tree = publish_doctree(
                text, source_path=str(path), settings_overrides=settings
            )
    except Exception as error:  # docutils puede detenerse con varias clases
        raise InterpretationError(f"{path}: {error}") from error
    if messages.getvalue().strip():
        raise InterpretationError(messages.getvalue().strip())
    document = DocumentStructure(path=path, format=RST, text=text)
    collector = _Collector(document)
    for node in tree.findall():
        collector.visit(node)
    document.labels = sorted(labels_of(tree))
    document.anchors.update(document.labels)
    if collector.region is not None:
        del document.regions[collector.region]
    return document
