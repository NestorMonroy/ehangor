"""Comparación estructural de una conversión documental (antes y después).

Compara, documento a documento, la representación estructurada de una raíz
documental antes de una conversión (Markdown) y después (RST, o Markdown
adaptado en una raíz mixta), sin comparar texto ni HTML (instrucción 1.3.0,
§67, §85 y §86). Tres niveles:

1. **Lectores de los verificadores** (`source_documents.read_document`):
   título, campos, encabezados, listas de primer nivel con sus números,
   tablas con su sección y su región, regiones generadas, negritas, términos y
   referencias. Es lo que leen los verificadores de requisitos, cumplimiento y
   enlaces.
2. **Bloques del documento**, para todo documento, también los narrativos
   (§86): la secuencia de encabezados, párrafos, campos, listas y elementos
   (con su número), tablas y celdas, citas, transiciones, bloques de código
   (lenguaje y contenido), directivas (`toctree` con sus opciones y entradas,
   `mermaid` con su fuente), marcas de secciones generadas y comentarios. El
   Markdown se lee con el analizador de MyST (lo que se publica); el RST con
   docutils y los sustitutos de Sphinx de `rst_reader.py`.
3. **Modelo de requisitos** (`requirements_sources.snapshot`) de la raíz
   completa, si las dos raíces lo contienen: identidad, estados, flujos,
   pasos, criterios, relaciones, procedencia, horizontes y tablas leídas.

Las referencias se comparan por su destino neutral, no por su forma: un
enlace `[t](x.md#ancla)` y un `:ref:` a la etiqueta de ese encabezado son la
misma referencia si nombran el mismo documento y el mismo encabezado (por su
título); `[t](x.md)` y `:doc:` si nombran el mismo documento; `[t](archivo)`
y `:download:` si nombran el mismo archivo. El texto se compara sin marcas y
con los espacios normalizados.

Transformaciones de la conversión que la comparación conoce (y solo esas): la
lista de cabecera `- **Nombre:** valor` es la lista de campos tras el título,
con los elementos que no son campos en una lista después; las etiquetas nuevas
(`.. _x:`, `(x)=`) no son contenido; un comentario vacío `..` separa bloques.

**No omite nada en silencio:** un nodo de docutils o de Markdown que no sabe
comparar, un documento que no se puede leer o una referencia que no se puede
resolver hacen que la comparación rehúse (código 2, sin veredicto).

Uso, desde la raíz del repositorio:

    uv run python -m tools.documentation.compare_conversion
        --root ANTES [--documentation-root docs/source]
        --compare-root DESPUES [--compare-documentation-root docs/source]
        [--paths RUTA ...] [--json EVIDENCIA]

Termina con 0 si son equivalentes, con 1 si hay diferencias y con 2 si no
pudo interpretar algo.
"""

import argparse
import difflib
import io
import json
import posixpath
import re
import sys
from collections import Counter
from collections.abc import Iterator, Sequence
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, ClassVar

from docutils import nodes
from docutils.core import publish_doctree
from docutils.parsers.rst import Directive, directives
from markdown_it.tree import SyntaxTreeNode

from tools.documentation.anchors import CODE_BLOCK
from tools.documentation.convert_markdown import (
    ConversionError,
    Root,
    Writer,
    heading_anchors,
    slug_label,
)
from tools.documentation.document_structure import (
    DocumentStructure,
    InterpretationError,
    markdown_inline,
)
from tools.documentation.layout import DOCUMENTATION_ROOT
from tools.documentation.markdown_reader import FIELD, STRONG
from tools.documentation.rst_reader import SETTINGS, sphinx_namespace
from tools.documentation.source_documents import (
    SUFFIXES,
    UnresolvedSourceError,
    read_document,
)

PASS, FAIL, REFUSED = 0, 1, 2
SPACES = re.compile(r"\s+")
Block = tuple[Any, ...]
Target = tuple[str, ...]


class ComparisonError(Exception):
    """Algo no se pudo interpretar: no hay veredicto."""


def normal(text: str) -> str:
    """Texto con los espacios normalizados."""
    return SPACES.sub(" ", text).strip()


def code(text: str) -> str:
    """Contenido de un bloque literal como lo conserva docutils."""
    lines = [line.expandtabs(8).rstrip() for line in text.split("\n")]
    return "\n".join(lines).strip("\n")


@dataclass
class Document:
    """Documento de un lado: estructura de los lectores y bloques."""

    docname: str
    path: Path
    structure: DocumentStructure
    blocks: list[Block] = field(default_factory=list)


class Side:
    """Una raíz documental: documentos, encabezados y etiquetas."""

    def __init__(self, root: Path, documentation: Path) -> None:
        """Lee la población de documentos de la raíz."""
        self.base = (root / documentation).resolve()
        if not self.base.is_dir():
            raise ComparisonError(f"{root / documentation}: canonical input missing")
        self.paths: dict[str, Path] = {}
        for suffix in SUFFIXES:
            for path in sorted(self.base.rglob(f"*{suffix}")):
                docname = path.relative_to(self.base).with_suffix("").as_posix()
                if docname in self.paths:
                    raise ComparisonError(f"{docname}: in more than one format")
                self.paths[docname] = path
        self.markdown = Root(self.base, [], slug_label)
        self.labels: dict[str, tuple[str, str]] = {}
        self.titles: dict[tuple[str, str], str] = {}
        self.rst_trees: dict[str, nodes.document] = {}
        for docname, path in sorted(self.paths.items()):
            if path.suffix == ".rst":
                self._index_rst(docname, path)
            else:
                self._index_markdown(docname)

    def _index_markdown(self, docname: str) -> None:
        """Anclas y etiquetas `(x)=` de un documento Markdown."""
        source = self.markdown.sources[docname]
        for node, anchor in heading_anchors(source.tree):
            self.titles[(docname, anchor)] = md_plain(node.children[0])
        children = source.tree.children
        for index, node in enumerate(children):
            if node.type != "myst_target":
                continue
            following = children[index + 1] if index + 1 < len(children) else None
            title = (
                md_plain(following.children[0])
                if following is not None and following.type == "heading"
                else ""
            )
            self.labels[str(node.content).strip().lower()] = (docname, title)

    def _index_rst(self, docname: str, path: Path) -> None:
        """Etiquetas de un documento RST con el título de su sección."""
        tree = parse_rst(path)
        self.rst_trees[docname] = tree
        for name, explicit in tree.nametypes.items():
            identifier = tree.nameids.get(name)
            node = tree.ids.get(identifier) if identifier else None
            if not explicit or node is None or node.get("refuri"):
                continue
            title = ""
            if isinstance(node, nodes.section):
                heading = node.next_node(nodes.title)
                title = normal(heading.astext()) if heading is not None else ""
            self.labels[name.lower()] = (docname, title)

    def markdown_target(self, docname: str, href: str) -> Target:
        """Destino neutral de un enlace Markdown."""
        try:
            target = self.markdown.resolve(docname, href)
        except ConversionError as error:
            # El material de terceros no se modifica: su enlace roto se
            # compara tal cual (check_links lo informa aparte).
            if self.markdown.is_third_party(docname):
                return ("unresolved", href)
            raise ComparisonError(str(error)) from error
        if target.kind == "external":
            return ("external", target.value)
        if target.kind == "doc":
            return ("doc", target.docname)
        if target.kind == "section":
            return (
                "section",
                target.docname,
                self.titles[(target.docname, target.anchor)],
            )
        if target.kind == "label":
            return self.label_target(target.value)
        return ("download", self.file(docname, target.value))

    def file(self, docname: str, value: str) -> str:
        """Archivo relativo a la raíz documental."""
        if value.startswith("/"):
            return value.lstrip("/")
        return posixpath.normpath(posixpath.join(posixpath.dirname(docname), value))

    def label_target(self, label: str) -> Target:
        """Destino neutral de una etiqueta."""
        found = self.labels.get(label.lower())
        if found is None:
            raise ComparisonError(f"undefined label {label}")
        docname, title = found
        return ("section", docname, title) if title else ("doc", docname)

    def rst_target(self, docname: str, kind: str, value: str) -> Target:
        """Destino neutral de una referencia RST."""
        if kind == "ref":
            return self.label_target(value)
        if kind == "doc":
            stem = (
                value.lstrip("/")
                if value.startswith("/")
                else posixpath.normpath(
                    posixpath.join(posixpath.dirname(docname), value)
                )
            )
            return ("doc", stem)
        if kind == "download":
            return ("download", self.file(docname, value))
        if kind == "term":
            return ("term", value)
        if kind == "external":
            return ("external", value)
        raise ComparisonError(f"{docname}: reference of unknown kind {kind}")

    def read(self, docname: str) -> Document:
        """Documento con su estructura y sus bloques."""
        path = self.paths[docname]
        structure = read_document(path)
        document = Document(docname, path, structure)
        if path.suffix == ".rst":
            document.blocks = RstBlocks(self, docname).run(self.rst_trees[docname])
        else:
            document.blocks = MarkdownBlocks(self, docname).run()
        return document


def md_plain(node: SyntaxTreeNode) -> str:
    """Texto visible de un nodo en línea de Markdown."""
    if node.type in ("text", "code_inline"):
        return str(node.content)
    if node.type in ("softbreak", "hardbreak"):
        return " "
    if node.type == "html_inline":
        return str(node.content)
    return normal("".join(md_plain(child) for child in node.children))


class MarkdownBlocks:
    """Bloques de un documento Markdown, como los interpreta MyST."""

    def __init__(self, side: Side, docname: str) -> None:
        """Prepara el recorrido de un documento."""
        self.side = side
        self.docname = docname
        self.source = side.markdown.sources[docname]
        self.writer = Writer(side.markdown, self.source)

    def run(self) -> list[Block]:
        """Bloques del documento."""
        return list(self.walk(self.source.tree.children))

    def inline(self, node: SyntaxTreeNode) -> tuple[str, tuple[Target, ...]]:
        """Texto y destinos de un contenido en línea."""
        targets = tuple(
            self.side.markdown_target(self.docname, str(child.attrs.get("href", "")))
            for child in node.walk()
            if child.type == "link"
        )
        return md_plain(node), targets

    def walk(self, children: list[SyntaxTreeNode]) -> Iterator[Block]:
        """Bloques de una secuencia de nodos."""
        for node in children:
            yield from self.block(node)

    def block(self, node: SyntaxTreeNode) -> Iterator[Block]:  # noqa: C901
        """Bloques de un nodo."""
        kind = node.type
        if kind == "heading":
            yield ("heading", int(node.tag[1]), *self.inline(node.children[0]))
        elif kind == "paragraph":
            yield ("paragraph", *self.inline(node.children[0]))
        elif kind == "bullet_list" and node is self.writer.header_list:
            yield from self.header_list(node)
        elif kind in ("bullet_list", "ordered_list"):
            yield from self.item_list(node, list(node.children))
        elif kind == "table":
            yield from self.table(node)
        elif kind in ("fence", "colon_fence"):
            yield self.fence(node)
        elif kind == "code_block":
            yield ("code", "", code(str(node.content)))
        elif kind == "blockquote":
            yield ("quote",)
            yield from self.walk(node.children)
            yield ("end-quote",)
        elif kind == "hr":
            yield ("transition",)
        elif kind == "html_block":
            yield self.html(node)
        elif kind == "front_matter":
            yield ("front-matter", code(str(node.content)))
        elif kind == "myst_target":
            return
        else:
            raise ComparisonError(f"{self.docname}: Markdown block {kind} not compared")

    def header_list(self, node: SyntaxTreeNode) -> Iterator[Block]:
        """La lista de cabecera: campos y, después, los demás elementos."""
        items = list(node.children)
        rest = []
        for item in items:
            found = self.writer._field(item)
            if found is None:
                rest.append(item)
                continue
            name = found[0]
            text, targets = self.inline(item.children[0].children[0])
            value = normal(text.removeprefix(f"{name}:"))
            yield ("field", name, value, targets)
            yield from self.walk(item.children[1:])
        if rest:
            yield from self.item_list(node, rest)

    def item_list(
        self, node: SyntaxTreeNode, items: list[SyntaxTreeNode]
    ) -> Iterator[Block]:
        """Lista con sus elementos numerados."""
        ordered = node.type == "ordered_list"
        start = int(str(node.attrs.get("start", 1))) if ordered else 0
        yield ("list", ordered)
        for index, item in enumerate(items):
            yield ("item", start + index if ordered else None)
            yield from self.walk(item.children)
        yield ("end-list",)

    def table(self, node: SyntaxTreeNode) -> Iterator[Block]:
        """Tabla: forma y celdas."""
        rows = [
            (part.type == "thead", row)
            for part in node.children
            for row in part.children
        ]
        width = len(rows[0][1].children) if rows else 0
        yield ("table", sum(1 for head, _ in rows if head), len(rows), width)
        for _, row in rows:
            for cell in row.children:
                if cell.children:
                    yield ("cell", *self.inline(cell.children[0]))
                else:
                    yield ("cell", "", ())

    def fence(self, node: SyntaxTreeNode) -> Block:
        """Bloque de código o directiva."""
        info = str(node.info).strip()
        content = str(node.content)
        name = info[1:].partition("}")[0].strip() if info.startswith("{") else ""
        if info.split(" ")[0] == "mermaid" or name == "mermaid":
            return ("directive", "mermaid", code(content))
        if name == "toctree":
            options, body = self.writer._directive_options(node, content)
            entries = tuple(line.strip() for line in body.split("\n") if line.strip())
            return ("directive", "toctree", tuple(sorted(options)), entries)
        if name:
            # Otra directiva: se compara tal cual (solo entre dos Markdown; en
            # RST su contenido sería otro árbol y la comparación rehúsa).
            argument = info[1:].partition("}")[2].strip()
            return ("directive", name, argument, code(content))
        if node.type == "colon_fence":
            return ("colon-fence", info, code(content))
        return ("code", info.split(" ")[0], code(content))

    def html(self, node: SyntaxTreeNode) -> Block:
        """Marca de sección generada o comentario."""
        text = str(node.content).strip()
        match = re.match(r"^<!-- ([\w-]+):(start|end) -->$", text)
        if match:
            return ("marker", match.group(1), match.group(2))
        comment = re.match(r"^<!--(.*?)-->$", text, re.DOTALL)
        if comment:
            return ("comment", normal(comment.group(1)))
        raise ComparisonError(f"{self.docname}: HTML block not compared")


class _Capture(Directive):
    """Directiva que conserva su nombre, opciones y contenido para comparar."""

    has_content = True
    optional_arguments = 1
    final_argument_whitespace = True
    option_spec: ClassVar[dict[str, Any]] = {
        name: directives.unchanged
        for name in (
            "maxdepth",
            "caption",
            "hidden",
            "glob",
            "titlesonly",
            "name",
            "numbered",
            "reversed",
            "includehidden",
        )
    }

    def run(self) -> list[nodes.Node]:
        """Un contenedor con los datos de la directiva."""
        node = nodes.container(
            classes=["captured"],
            directive=self.name,
            options=tuple(sorted((k, v or "") for k, v in self.options.items())),
            content="\n".join(self.content),
        )
        return [node]


def parse_rst(path: Path) -> nodes.document:
    """Árbol de docutils de un documento RST, con `toctree` y `mermaid` capturados."""
    messages = io.StringIO()
    settings = SETTINGS | {"warning_stream": messages}
    try:
        with sphinx_namespace():
            directives.register_directive("toctree", _Capture)
            directives.register_directive("mermaid", _Capture)
            tree = publish_doctree(
                path.read_text("utf-8"),
                source_path=str(path),
                settings_overrides=settings,
            )
    except Exception as error:  # docutils puede detenerse con varias clases
        raise ComparisonError(f"{path}: {error}") from error
    if messages.getvalue().strip():
        raise ComparisonError(messages.getvalue().strip())
    # Los mensajes informativos de docutils (por debajo del nivel de aviso) no
    # son contenido; los avisos y errores ya hicieron rehusar la lectura.
    for message in list(tree.findall(nodes.system_message)):
        if message["level"] < 2 and message.parent is not None:
            message.parent.remove(message)
    document: nodes.document = tree
    return document


class RstBlocks:
    """Bloques de un documento RST a partir del árbol de docutils."""

    def __init__(self, side: Side, docname: str) -> None:
        """Prepara el recorrido de un documento."""
        self.side = side
        self.docname = docname

    def run(self, tree: nodes.document) -> list[Block]:
        """Bloques del documento."""
        return list(self.walk(tree.children, 0))

    def inline(self, node: nodes.Element) -> tuple[str, tuple[Target, ...]]:
        """Texto y destinos de un elemento en línea."""
        targets = []
        for child in node.findall(lambda n: isinstance(n, nodes.Inline)):
            if isinstance(child, nodes.inline) and child.get("reftype"):
                targets.append(
                    self.side.rst_target(
                        self.docname, child["reftype"], child["reftarget"]
                    )
                )
            elif isinstance(child, nodes.reference) and child.get("refuri"):
                uri = child["refuri"]
                kind = (
                    "external" if "://" in uri or uri.startswith("mailto:") else "path"
                )
                if kind == "path":
                    raise ComparisonError(f"{self.docname}: relative URI {uri}")
                targets.append(("external", uri))
        return normal(node.astext()), tuple(targets)

    def walk(self, children: Sequence[nodes.Node], depth: int) -> Iterator[Block]:
        """Bloques de una secuencia de nodos."""
        for node in children:
            yield from self.block(node, depth)

    def block(self, node: nodes.Node, depth: int) -> Iterator[Block]:  # noqa: C901
        """Bloques de un nodo."""
        if isinstance(node, nodes.section):
            title = node.next_node(nodes.title)
            assert title is not None
            yield ("heading", depth + 1, *self.inline(title))
            yield from self.walk(
                [c for c in node.children if not isinstance(c, nodes.title)], depth + 1
            )
        elif isinstance(node, nodes.paragraph):
            yield ("paragraph", *self.inline(node))
        elif isinstance(node, nodes.field_list):
            for field_node in node.children:
                assert isinstance(field_node, nodes.field)
                name, body = field_node.children
                paragraphs = [
                    c for c in body.children if isinstance(c, nodes.paragraph)
                ]
                first = paragraphs[0] if paragraphs else None
                text, targets = self.inline(first) if first is not None else ("", ())
                yield ("field", normal(name.astext()), text, targets)
                rest = [c for c in body.children if c is not first]
                yield from self.walk(rest, depth)
        elif isinstance(node, nodes.bullet_list | nodes.enumerated_list):
            ordered = isinstance(node, nodes.enumerated_list)
            start = int(node.get("start", 1))
            yield ("list", ordered)
            for index, item in enumerate(node.children):
                yield ("item", start + index if ordered else None)
                yield from self.walk(item.children, depth)
            yield ("end-list",)
        elif isinstance(node, nodes.table):
            yield from self.table(node)
        elif isinstance(node, nodes.literal_block):
            found: list[str] = list(node.get("classes", []))
            classes = [name for name in found if name != "code"]
            yield ("code", classes[0] if classes else "", code(node.astext()))
        elif isinstance(node, nodes.container) and "captured" in node["classes"]:
            yield self.captured(node)
        elif isinstance(node, nodes.block_quote):
            yield ("quote",)
            yield from self.walk(node.children, depth)
            yield ("end-quote",)
        elif isinstance(node, nodes.transition):
            yield ("transition",)
        elif isinstance(node, nodes.comment):
            yield from self.comment(node)
        elif isinstance(node, nodes.target):
            return
        else:
            name = type(node).__name__
            raise ComparisonError(
                f"{self.docname}:{node.line}: docutils node {name} not compared"
            )

    def comment(self, node: nodes.comment) -> Iterator[Block]:
        """Marca, comentario o separador vacío."""
        text = node.astext().strip()
        if not text:
            return
        match = re.match(r"^([\w-]+):(start|end)$", text)
        if match:
            yield ("marker", match.group(1), match.group(2))
        else:
            yield ("comment", normal(text))

    def table(self, node: nodes.table) -> Iterator[Block]:
        """Tabla: forma y celdas."""
        group = node.next_node(nodes.tgroup)
        assert group is not None
        rows: list[tuple[bool, nodes.Node]] = []
        for part in group.children:
            if isinstance(part, nodes.thead | nodes.tbody):
                rows += [(isinstance(part, nodes.thead), row) for row in part.children]
        yield (
            "table",
            sum(1 for head, _ in rows if head),
            len(rows),
            int(group["cols"]),
        )
        for _, row in rows:
            for entry in row.children:
                paragraphs = [
                    c for c in entry.children if isinstance(c, nodes.paragraph)
                ]
                if len(paragraphs) != len(entry.children):
                    raise ComparisonError(
                        f"{self.docname}:{row.line}: cell with blocks"
                    )
                if not paragraphs:
                    yield ("cell", "", ())
                    continue
                texts = [self.inline(p) for p in paragraphs]
                yield (
                    "cell",
                    " ".join(t for t, _ in texts),
                    tuple(r for _, refs in texts for r in refs),
                )

    def captured(self, node: nodes.container) -> Block:
        """Directiva capturada."""
        name = node["directive"]
        if name == "mermaid":
            return ("directive", "mermaid", code(node["content"]))
        entries = tuple(
            line.strip() for line in node["content"].split("\n") if line.strip()
        )
        return ("directive", "toctree", node["options"], entries)


def structure_view(document: Document, side: Side) -> dict[str, Any]:
    """Lo que leen los verificadores, sin formato."""
    structure = document.structure
    fields = {name: value.plain for name, value in structure.fields.items()}
    lists = []
    for index, block in enumerate(structure.lists):
        items = [(item.number, item.content.plain) for item in block.items]
        if structure.format == "markdown" and index == 0 and fields:
            items = [
                (number, text)
                for (number, text), item in zip(items, block.items, strict=True)
                if not FIELD.match(item.content.source)
            ]
            if not items:
                continue
        lists.append([block.section, block.ordered, items])
    references: Counter[str] = Counter()
    for reference in structure.references:
        references[
            repr(reference_target(document, side, reference.kind, reference.target))
        ] += 1
    return {
        "title": structure.title.plain if structure.title else None,
        "fields": fields,
        "headings": [[h.level, h.title.plain] for h in structure.headings],
        "lists": lists,
        "tables": [
            [t.section, t.region, [[c.plain for c in r] for r in t.header], t.cells()]
            for t in structure.tables
        ],
        "regions": {
            name: [[[c.plain for c in r] for r in t.header + t.rows] for t in tables]
            for name, tables in structure.regions.items()
        },
        "strong": strong_view(structure),
        "terms": sorted(structure.terms),
        "references": dict(sorted(references.items())),
    }


def strong_view(structure: DocumentStructure) -> list[str]:
    """Negritas sin marcas; en Markdown, sin los nombres de los campos.

    El lector Markdown guarda la negrita tal cual (con sus marcas interiores)
    y los nombres de los campos de cabecera (`**Estado:**`), que en RST son
    nombres de campo.
    """
    if structure.format != "markdown":
        return sorted(structure.strong)
    names = Counter(f"{name}:" for name in header_field_names(structure))
    counted = Counter(
        markdown_inline(text).plain
        for text in STRONG.findall(strip_fences(structure.text))
    )
    counted.subtract(names)
    return sorted(text for text, count in counted.items() if count > 0)


def header_field_names(structure: DocumentStructure) -> list[str]:
    """Nombres de los campos de la lista de cabecera de un documento Markdown."""
    if not structure.lists or not structure.fields:
        return []
    return [
        match.group(1).strip()
        for item in structure.lists[0].items
        if (match := FIELD.match(item.content.source))
    ]


def strip_fences(text: str) -> str:
    """Texto sin bloques de código cercados."""
    return CODE_BLOCK.sub("", text)


def reference_target(document: Document, side: Side, kind: str, target: str) -> Target:
    """Destino neutral de una referencia de los lectores."""
    if document.path.suffix == ".md":
        if kind == "external":
            return ("external", target)
        return side.markdown_target(document.docname, target)
    return side.rst_target(document.docname, kind, target)


def compare_documents(
    before: Document, after: Document, side_before: Side, side_after: Side
) -> list[str]:
    """Diferencias entre las dos versiones de un documento."""
    found: list[str] = []
    first = structure_view(before, side_before)
    second = structure_view(after, side_after)
    for key in first:
        found += [
            f"{before.docname}: readers/{key}: {item}"
            for item in item_differences(first[key], second[key])
        ]
    if before.blocks != after.blocks:
        matcher = difflib.SequenceMatcher(
            a=before.blocks, b=after.blocks, autojunk=False
        )
        for tag, a1, a2, b1, b2 in matcher.get_opcodes():
            if tag == "equal":
                continue
            found.append(
                f"{before.docname}: blocks {tag} {a1}:{a2} -> {b1}:{b2}: "
                f"{before.blocks[a1:a2][:2]!r} -> {after.blocks[b1:b2][:2]!r}"
            )
    return found


def item_differences(first: Any, second: Any) -> list[str]:
    """Elementos de una dimensión presentes solo en un lado, en orden."""
    if first == second:
        return []
    if isinstance(first, dict):
        keys = sorted(set(first) | set(second), key=str)
        return [
            f"{key!s}: {first.get(key)!r} != {second.get(key)!r}"
            for key in keys
            if first.get(key) != second.get(key)
        ]
    if isinstance(first, list):
        dump = [json.dumps(item, ensure_ascii=False) for item in first]
        other = [json.dumps(item, ensure_ascii=False) for item in second]
        found = [f"only before {item}" for item in dump if item not in other]
        found += [f"only after {item}" for item in other if item not in dump]
        return found or ["same elements in a different order"]
    return [f"{first!r} != {second!r}"]


def requirements(
    before: tuple[Path, Path], after: tuple[Path, Path]
) -> dict[str, Any] | None:
    """Comparación del modelo de requisitos, si las dos raíces lo contienen."""
    from tools.requirements.requirements_sources import (
        Sources,
        differences,
        refusal_reasons,
        snapshot,
    )

    sides = [Sources(*before), Sources(*after)]
    if any(refusal_reasons(sources) for sources in sides):
        return None
    first, second = (snapshot(sources) for sources in sides)
    return {
        "population": first["population"],
        "differences": differences(first, second),
    }


def compare(
    before: tuple[Path, Path], after: tuple[Path, Path], paths: list[str] | None
) -> dict[str, Any]:
    """Evidencia de la comparación; ComparisonError si no hay veredicto."""
    side_before, side_after = Side(*before), Side(*after)
    names = sorted(side_before.paths) if paths is None else paths
    differences: list[str] = []
    formats: Counter[str] = Counter()
    blocks = 0
    kinds: Counter[str] = Counter()
    converted: list[str] = []
    for docname in names:
        if docname not in side_before.paths:
            raise ComparisonError(f"{docname}: not in the first root")
        if docname not in side_after.paths:
            differences.append(f"{docname}: missing in the second root")
            continue
        first, second = side_before.read(docname), side_after.read(docname)
        formats[f"{first.path.suffix}->{second.path.suffix}"] += 1
        if first.path.suffix != second.path.suffix:
            converted.append(docname)
        blocks += len(first.blocks)
        kinds.update(block[0] for block in first.blocks)
        differences += compare_documents(first, second, side_before, side_after)
    if paths is None:
        differences += [
            f"{docname}: only in the second root"
            for docname in sorted(set(side_after.paths) - set(side_before.paths))
        ]
    model = requirements(before, after) if paths is None else None
    if model is not None:
        differences += [f"requirements{d}" for d in model["differences"]]
    return {
        "documents": len(names),
        "formats": dict(sorted(formats.items())),
        "blocks": blocks,
        "block_kinds": dict(sorted(kinds.items())),
        "converted": converted,
        "requirements_population": model["population"] if model else None,
        "differences": differences,
    }


def accepted(path: Path | None) -> dict[str, str]:
    """Diferencias aceptadas, cada una con su justificación.

    Archivo JSON: `{"accepted": [{"difference": "...", "reason": "..."}]}`.
    Una diferencia aceptada se informa aparte y no hace fallar; una aceptación
    que no corresponde a ninguna diferencia es un problema (queda obsoleta).
    """
    if path is None:
        return {}
    data = json.loads(path.read_text("utf-8"))
    return {item["difference"]: item["reason"] for item in data["accepted"]}


def main(argv: list[str] | None = None) -> int:
    """Compara dos raíces: 0 equivalentes, 1 diferencias, 2 sin veredicto."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--documentation-root", type=Path, default=DOCUMENTATION_ROOT)
    parser.add_argument("--compare-root", type=Path, required=True)
    parser.add_argument("--compare-documentation-root", type=Path)
    parser.add_argument("--paths", nargs="+")
    parser.add_argument("--json", type=Path)
    parser.add_argument("--accept", type=Path, help="justified differences (JSON)")
    arguments = parser.parse_args(argv)
    before = (arguments.root.resolve(), arguments.documentation_root)
    after = (
        arguments.compare_root.resolve(),
        arguments.compare_documentation_root or arguments.documentation_root,
    )
    paths = (
        [Path(p).with_suffix("").as_posix() for p in arguments.paths]
        if arguments.paths
        else None
    )
    try:
        evidence = compare(before, after, paths)
    except (
        ComparisonError,
        InterpretationError,
        UnresolvedSourceError,
        ConversionError,
    ) as error:
        print(error)
        print("comparison: REFUSED (no verdict emitted)")
        return REFUSED
    justified = accepted(arguments.accept)
    found = evidence["differences"]
    evidence["accepted"] = [
        {"difference": d, "reason": justified[d]} for d in found if d in justified
    ]
    evidence["differences"] = [d for d in found if d not in justified]
    converted = set(evidence["converted"])
    evidence["stale_acceptances"] = sorted(
        d for d in set(justified) - set(found) if d.split(": ", 1)[0] in converted
    )
    for difference in evidence["differences"]:
        print(difference)
    for difference in evidence["stale_acceptances"]:
        print(f"accepted difference not found: {difference}")
    if arguments.json:
        arguments.json.write_text(
            json.dumps(evidence, ensure_ascii=False, indent=1) + "\n", "utf-8"
        )
    count = len(evidence["differences"]) + len(evidence["stale_acceptances"])
    print(
        f"documents: {evidence['documents']}; blocks: {evidence['blocks']}; "
        f"formats: {evidence['formats']}; accepted: {len(evidence['accepted'])}"
    )
    print("comparison: " + ("EQUIVALENT" if not count else f"{count} differences"))
    return PASS if not count else FAIL


if __name__ == "__main__":
    sys.exit(main())
