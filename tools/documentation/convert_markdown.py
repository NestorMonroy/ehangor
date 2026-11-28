r"""Conversión de documentos Markdown (MyST) a reStructuredText.

Instrumento de migración de la transición documental (instrucción 1.3.0, §83 a
§87): convierte los documentos propios de una raíz documental a la forma del
estándar de representación RST (`standards/rst-representation`), de modo que
la conversión sea mecánica, determinista y comprobable con
`compare_conversion.py`. No decide contenido: un documento que no se puede
convertir sin pérdida o sin adivinar se rehúsa (código 2) con su causa.

**Interpretación.** El Markdown se interpreta con el mismo analizador que lo
publica, `markdown-it` con la configuración de MyST de `conf.py`
(`myst_parser.parsers.mdit.create_md_parser`, `colon_fence`), y no con
expresiones regulares: lo que se convierte es lo que hoy se publica. pandoc
3.1.3 (`gfm`/`commonmark_x` → `rst`) se evaluó y no se usa: escribe tablas de
rejilla (R15) y encabezados sin la forma del §3 (R1), no conoce los bloques
`{toctree}`, las marcas de secciones generadas ni la lista de campos (R2), y
un filtro tendría que reescribir todas esas construcciones; además no está en
`uv.lock` (no sería reproducible en el entorno fijado).

**Forma producida** (estándar RST):

- Etiqueta del documento antes del título (§5, R3) y título con `=` encima y
  debajo; secciones `-`, subsecciones `~`, cuarto nivel `^` (§3, R1).
- La lista de cabecera `- **Nombre:** valor` → lista de campos tras el título
  (§4, R2); los elementos que no son campos quedan en una lista de viñetas
  después de ella.
- Listas con `-` y listas numeradas con números explícitos (§7, R14).
- Todas las tablas → `list-table` con `:header-rows: 1` (§8, R6, R15). Las
  tablas entre marcas sin referencias son vistas: se escriben con
  `generated_sections.render_view`, la misma función con la que las escribe su
  generador, para que la comparación textual del verificador se conserve.
- Bloques de código → `code-block`; ```` ```{toctree} ```` → `toctree`;
  ```` ```mermaid ```` y ```` ```{mermaid} ```` → `mermaid`; ```` ```{x} ````
  y `:::{x}` (colon_fence) → la directiva `x` (contenido Markdown convertido
  salvo en las directivas de contenido literal).
- `<!-- x:start -->` / `<!-- x:end -->` → `.. x:start` / `.. x:end` (§14).
- Enlaces: `[t](ruta.md#ancla)` y `[t](#ancla)` → `:ref:` a la etiqueta del
  encabezado, que se crea antes de él; `[t](ruta.md)` → `:doc:` con la ruta
  absoluta desde la raíz documental; `[t](archivo)` a un archivo que no es
  documento → `:download:` (lo que hace MyST); externos → enlace anónimo. Las
  rutas en código (por ejemplo `git show sha:docs/...`) no se tocan.

**Etiquetas.** Solo se etiqueta lo que se cita, además del documento (§5). El
esquema es parametrizable (`--label-scheme modulo:funcion`); el de omisión,
`slug_label`, es la ruta del documento sin extensión con `/` → `-` y,
para una sección, `-` y su ancla de GitHub (`anchors.github_anchor`), las dos
normalizadas a `[a-z0-9-]` (`slug_label`, estrategia documental, §19).

**Lotes.** Con `--paths` se convierte un lote; los documentos Markdown que
quedan se adaptan para que la raíz mixta siga construyéndose y verificándose:
un enlace suyo a un documento convertido pasa a `[t](#etiqueta)` (sección) o a
`[t](ruta.rst)` (documento), formas que MyST resuelve, y un encabezado suyo
citado desde un documento convertido recibe su etiqueta `(etiqueta)=`. Los
archivos fuera de la raíz indicados con `--referrer` (por omisión `README.md`)
cambian `ruta.md` por `ruta.rst` en sus enlaces a documentos convertidos.

**Defectos de origen.** Se rehúsa, con su ubicación, lo que el verificador y
la publicación leen distinto: filas de tabla con más celdas que el encabezado
(la publicación descarta las sobrantes; el verificador las conserva), líneas
de tabla sin fila separadora (la publicación las muestra como párrafo), texto
pegado a una tabla (la publicación lo convierte en fila) y marcadores `<x>`
que markdown-it toma por HTML (la publicación no los muestra). Se
corrigen en el origen antes de convertir (§84: no se resuelven en silencio).

**Límites declarados.** RST no anida marcas en línea: el código o la cursiva
dentro de una negrita o de un enlace se escriben como texto de esa negrita o
de ese enlace (el texto se conserva; la presentación interior no). Un salto de
línea forzado, una imagen o HTML que no sea un comentario se rehúsan.

Uso, desde la raíz del repositorio:

    uv run python -m tools.documentation.convert_markdown
        [--root RUTA] [--documentation-root doc]
        [--paths RUTA ...] [--referrer README.md ...]
        [--label-scheme modulo:funcion] [--dry-run]

Termina con 0 si convirtió (o no había nada que convertir: es idempotente),
con 2 si rehúsa; en ese caso no escribe nada.
"""

import argparse
import importlib
import posixpath
import re
import sys
import unicodedata
from collections.abc import Callable, Iterable, Iterator
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import unquote

from docutils.utils import column_width, punctuation_chars
from markdown_it.renderer import RendererHTML
from markdown_it.tree import SyntaxTreeNode
from myst_parser.config.main import MdParserConfig
from myst_parser.parsers.mdit import create_md_parser

from tools.documentation.anchors import github_anchor
from tools.documentation.generated_sections import GeneratedTable, View, render_view
from tools.documentation.layout import DOCUMENTATION_ROOT, THIRD_PARTY_MATERIAL
from tools.documentation.markdown_reader import split_cells

PASS, REFUSED = 0, 2
LabelScheme = Callable[[str, str | None], str]

PARSER = create_md_parser(
    MdParserConfig(enable_extensions={"colon_fence"}, heading_anchors=6),
    RendererHTML,
)
ADORNMENTS = {1: "=", 2: "-", 3: "~", 4: "^", 5: '"', 6: "'"}
MARKER = re.compile(r"^<!-- ([\w-]+):(start|end) -->$")
COMMENT = re.compile(r"^<!--(.*?)-->$", re.DOTALL)
FIELD = re.compile(r"^\*\*([^*:]+):\*\*\s*(.*)$", re.DOTALL)
SCHEME = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")
LITERAL_DIRECTIVES = frozenset(
    {"toctree", "mermaid", "code-block", "code", "literalinclude", "csv-table"}
)
CROSS_ROLES = frozenset({"ref", "doc", "term", "download"})
BEFORE_MARKUP = re.compile(
    rf"[\s{punctuation_chars.openers}{punctuation_chars.delimiters}]"
)
AFTER_MARKUP = re.compile(
    rf"[\s{punctuation_chars.closing_delimiters}{punctuation_chars.delimiters}"
    rf"{punctuation_chars.closers}]"
)
# Comienzos de bloque que RST interpretaría como estructura (viñeta,
# enumeración, campo, comentario, bloque de líneas, opción, doctest).
BLOCK_START = re.compile(
    r"^(?:[-+*\u2022\u2023\u2043](?:\s|$)"
    r"|(?:\d+|[a-zA-Z]|[ivxlcdmIVXLCDM]+|#)[.)](?:\s|$)"
    r"|\((?:\d+|[a-zA-Z]|[ivxlcdmIVXLCDM]+|#)\)(?:\s|$)"
    r"|:[^:\s][^:]*:(?:\s|$)"
    r"|\.\.(?:\s|$)"
    r"|\|(?:\s|$)"
    r"|--?\w"
    r"|/\w"
    r"|>>>"
    r"|__(?:\s|$))"
)
TEXT_SPECIAL = re.compile(r"[\\*`|]")
UNDERSCORE = re.compile(r"_(?![A-Za-z0-9À-ɏ])|(?<![A-Za-z0-9À-ɏ])_")
URI = re.compile(r"\b([a-zA-Z][a-zA-Z0-9+.-]*):(?=//)")
EMAIL = re.compile(r"(?<=[\w.+-])@(?=[\w-]+\.)")


class ConversionError(Exception):
    """Un documento no se puede convertir sin pérdida o sin adivinar."""


def slug(text: str) -> str:
    """ASCII en minúsculas: sin diacríticos, `[a-z0-9]` y guiones simples."""
    decomposed = unicodedata.normalize("NFKD", text)
    ascii_text = "".join(c for c in decomposed if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", "-", ascii_text.lower()).strip("-")


def slug_label(docname: str, anchor: str | None) -> str:
    """Esquema de etiquetas de omisión (estrategia documental, §19).

    Documento: `slug` de la ruta sin extensión con `/` → `-`; sección: la del
    documento, `-` y el `slug` de su ancla de GitHub (con el sufijo `-N` de
    los encabezados repetidos). El resultado es `[a-z0-9]+(-[a-z0-9]+)*`, de
    modo que el identificador HTML que genera docutils es la propia etiqueta.
    """
    label = slug(docname.replace("/", "-"))
    return f"{label}-{slug(anchor)}" if anchor else label


def path_anchor_label(docname: str, anchor: str | None) -> str:
    """Esquema alternativo: ruta con `-` y, si hay, el ancla sin normalizar."""
    label = docname.replace("/", "-")
    return f"{label}-{anchor}" if anchor else label


def load_scheme(specification: str) -> LabelScheme:
    """Esquema de etiquetas `modulo:funcion`."""
    module, _, name = specification.partition(":")
    scheme: LabelScheme = getattr(importlib.import_module(module), name)
    return scheme


def parse(text: str) -> SyntaxTreeNode:
    """Árbol de bloques de un texto Markdown, como lo interpreta MyST."""
    return SyntaxTreeNode(PARSER.parse(text))


def heading_anchors(tree: SyntaxTreeNode) -> list[tuple[SyntaxTreeNode, str]]:
    """Encabezados con su ancla de GitHub, con sufijo para los repetidos."""
    seen: dict[str, int] = {}
    found = []
    for node in tree.walk():
        if node.type != "heading":
            continue
        anchor = github_anchor(node.children[0].content)
        count = seen.get(anchor, 0)
        seen[anchor] = count + 1
        found.append((node, anchor if not count else f"{anchor}-{count}"))
    return found


def links(tree: SyntaxTreeNode) -> Iterator[tuple[SyntaxTreeNode, str]]:
    """Enlaces del documento (fuera de código) con su destino."""
    for node in tree.walk():
        if node.type == "link":
            yield node, str(node.attrs.get("href", ""))


@dataclass
class Source:
    """Documento Markdown de la raíz: texto, árbol y anclas."""

    path: Path
    docname: str
    text: str
    tree: SyntaxTreeNode = field(init=False)
    anchors: dict[str, SyntaxTreeNode] = field(init=False)

    def __post_init__(self) -> None:
        """Interpreta el documento una vez."""
        self.tree = parse(self.text)
        self.anchors = {anchor: node for node, anchor in heading_anchors(self.tree)}


@dataclass(frozen=True)
class Target:
    """Destino resuelto de un enlace."""

    kind: str  # external, section, label, doc, download
    value: str
    docname: str = ""
    anchor: str = ""


class Root:
    """La raíz documental: documentos, destinos citados y etiquetas."""

    def __init__(
        self, base: Path, converting: Iterable[str], scheme: LabelScheme
    ) -> None:
        """Lee la población y los destinos citados."""
        self.base = base
        self.scheme = scheme
        self.third_party = (base / THIRD_PARTY_MATERIAL).resolve()
        self.sources: dict[str, Source] = {}
        for path in sorted(base.rglob("*.md")):
            docname = path.relative_to(base).with_suffix("").as_posix()
            self.sources[docname] = Source(path, docname, path.read_text("utf-8"))
        self.rst = {
            path.relative_to(base).with_suffix("").as_posix()
            for path in sorted(base.rglob("*.rst"))
        }
        self.converting = set(converting)
        self.global_labels = self._existing_labels()
        self.cited: set[tuple[str, str]] = set()
        self.problems: list[str] = []
        for source in self.sources.values():
            for target in self.targets(source):
                if target.kind == "section":
                    self.cited.add((target.docname, target.anchor))

    def targets(self, source: Source) -> Iterator[Target]:
        """Destinos de los enlaces de un documento.

        Un destino roto del material de terceros se omite (no se modifica);
        uno de un documento propio se anota como problema.
        """
        for _, href in links(source.tree):
            try:
                yield self.resolve(source.docname, href)
            except ConversionError as error:
                if not self.is_third_party(source.docname):
                    self.problems.append(str(error))

    def _existing_labels(self) -> set[str]:
        """Etiquetas ya definidas: `(etiqueta)=` de MyST y `.. _etiqueta:`."""
        labels: set[str] = set()
        for source in self.sources.values():
            labels |= {
                str(node.content).strip().lower()
                for node in source.tree.walk()
                if node.type == "myst_target"
            }
        for docname in self.rst:
            text = (self.base / f"{docname}.rst").read_text("utf-8")
            labels |= {
                m.group(1).lower()
                for m in re.finditer(r"^\.\. _([^:`]+):\s*$", text, re.MULTILINE)
            }
        return labels

    def is_third_party(self, docname: str) -> bool:
        """Indica si el documento es material de terceros (no se convierte).

        El índice de la carpeta de terceros es propio: presenta el material.
        """
        path = (self.base / docname).resolve()
        index = (self.third_party / "index").resolve()
        return path.is_relative_to(self.third_party) and path != index

    def label(self, docname: str, anchor: str | None = None) -> str:
        """Etiqueta de un documento o de una de sus secciones."""
        return self.scheme(docname, anchor)

    def resolve(self, docname: str, href: str) -> Target:
        """Destino de un enlace de un documento; error si no existe."""
        if SCHEME.match(href):
            return Target("external", href)
        path_text, _, fragment = href.partition("#")
        path_text, fragment = unquote(path_text), unquote(fragment)
        if not path_text:
            return self._fragment(docname, docname, fragment, href)
        folder = posixpath.dirname(docname)
        joined = posixpath.normpath(posixpath.join(folder, path_text))
        stem, suffix = posixpath.splitext(joined)
        if suffix in (".md", ".rst") and (stem in self.sources or stem in self.rst):
            if fragment:
                return self._fragment(docname, stem, fragment, href)
            return Target("doc", f"/{stem}", stem)
        if (self.base / joined).is_file():
            if fragment:
                raise ConversionError(f"{docname}: anchor in a file link {href}")
            return Target("download", path_text)
        raise ConversionError(f"{docname}: link to a missing destination {href}")

    def _fragment(self, docname: str, target: str, fragment: str, href: str) -> Target:
        """Destino de un ancla: un encabezado del documento o una etiqueta."""
        source = self.sources.get(target)
        if source is not None and fragment in source.anchors:
            return Target("section", fragment, target, fragment)
        if fragment.lower() in self.global_labels:
            return Target("label", fragment.lower())
        raise ConversionError(f"{docname}: link to a missing anchor {href}")


def escape_text(text: str) -> str:
    """Texto sin marcas de RST: escapa lo que RST interpretaría."""
    text = TEXT_SPECIAL.sub(r"\\\g<0>", text)
    text = UNDERSCORE.sub(r"\\_", text)
    text = URI.sub(r"\1\\:", text)
    return EMAIL.sub(r"\\@", text)


def escape_role_text(text: str) -> str:
    """Texto visible de un rol o de un enlace."""
    return re.sub(r"([\\`<])", r"\\\1", text)


def guard_block_start(text: str) -> str:
    """Escapa el primer carácter si RST lo tomaría por estructura de bloque."""
    if BLOCK_START.match(text):
        return "\\" + text
    if text.endswith("::"):
        return text[:-2] + "\\::"
    return text


def plain(node: SyntaxTreeNode) -> str:
    """Texto visible de un nodo en línea, sin marcas."""
    if node.type in ("text", "code_inline"):
        return str(node.content)
    if node.type == "softbreak":
        return " "
    return "".join(plain(child) for child in node.children)


# Caracteres que la transformación tipográfica de Sphinx (smartquotes) cambia
# en el texto: ``--`` y ``---`` (rayas), ``...`` (puntos suspensivos) y
# comillas rectas. Dentro de un literal no se cambian; un literal que pasa a
# texto de una negrita o cursiva (RST no anida) los escapa para conservarlos.
TYPOGRAPHIC = re.compile(r"(?<=-)-|(?<=\.)\.|['\"]")


def escaped_plain(node: SyntaxTreeNode) -> str:
    """Texto visible escapado; el de un literal conserva su forma tipográfica."""
    if node.type == "code_inline":
        return TYPOGRAPHIC.sub(r"\\\g<0>", escape_text(str(node.content)))
    if node.type in ("text", "softbreak"):
        return escape_text(plain(node))
    return "".join(escaped_plain(child) for child in node.children)


@dataclass
class _Atom:
    """Fragmento de texto en línea: texto escapado o construcción con marcas."""

    text: str
    markup: bool


def join_atoms(atoms: list[_Atom]) -> str:
    r"""Une los fragmentos con `\ ` donde RST no reconocería la marca."""
    out = ""
    pending_after = False
    for atom in atoms:
        if not atom.text:
            continue
        closes = pending_after and not AFTER_MARKUP.match(atom.text[0])
        opens = atom.markup and out and not BEFORE_MARKUP.match(out[-1])
        if closes or opens:
            out += "\\ "
        out += atom.text
        pending_after = atom.markup
    return out


class Writer:
    """Escribe un documento Markdown en RST."""

    def __init__(self, root: Root, source: Source) -> None:
        """Prepara la escritura de un documento."""
        self.root = root
        self.source = source
        self.header_list: SyntaxTreeNode | None = None
        children = source.tree.children
        title_seen = False
        for node in children:
            if node.type == "heading" and node.tag == "h1" and not title_seen:
                title_seen = True
            elif node.type == "heading" and node.tag == "h2":
                break
            elif title_seen and node.type in ("bullet_list", "ordered_list"):
                self.header_list = node
                break
        self.anchor_of = {id(n): a for n, a in heading_anchors(source.tree)}
        self.title_written = False

    def fail(self, node: SyntaxTreeNode | None, message: str) -> ConversionError:
        """Error de conversión con su ubicación."""
        line = node.map[0] + 1 if node is not None and node.map else 0
        return ConversionError(f"{self.source.docname}.md:{line}: {message}")

    # Bloques -----------------------------------------------------------------

    def render(self) -> str:
        """Texto RST del documento."""
        lines = self.blocks(self.source.tree.children)
        if not self.title_written:
            raise self.fail(None, "document without a level-1 title")
        return "\n".join(lines).rstrip("\n") + "\n"

    def blocks(self, nodes: list[SyntaxTreeNode]) -> list[str]:
        """Bloques separados por líneas en blanco."""
        out: list[str] = []
        previous: SyntaxTreeNode | None = None
        index = 0
        while index < len(nodes):
            node = nodes[index]
            marker = self._marker(node)
            if marker and marker[1] == "start":
                end = self._region_end(nodes, index, marker[0])
                if end is not None:
                    self._separate(out)
                    out += self.region(marker[0], nodes[index + 1 : end])
                    previous = nodes[end]
                    index = end + 1
                    continue
            if self._needs_separator(previous, node):
                self._separate(out)
                out.append("..")
            lines = self.block(node)
            if lines:
                self._separate(out)
                out += lines
            previous = node
            index += 1
        return out

    @staticmethod
    def _separate(out: list[str]) -> None:
        """Línea en blanco entre bloques."""
        if out and out[-1] != "":
            out.append("")

    @staticmethod
    def _needs_separator(previous: SyntaxTreeNode | None, node: SyntaxTreeNode) -> bool:
        """Un comentario vacío evita que RST una o anide dos bloques."""
        if previous is None:
            return False
        lists = ("bullet_list", "ordered_list")
        if node.type in lists and previous.type == node.type:
            return True
        indented = ("blockquote", "fence", "colon_fence", "code_block")
        return node.type == "blockquote" and (
            previous.type in lists or previous.type in indented
        )

    def _marker(self, node: SyntaxTreeNode) -> tuple[str, str] | None:
        """Marca de sección generada de un bloque HTML."""
        if node.type != "html_block":
            return None
        match = MARKER.match(str(node.content).strip())
        return (match.group(1), match.group(2)) if match else None

    def _region_end(
        self, nodes: list[SyntaxTreeNode], start: int, name: str
    ) -> int | None:
        """Índice de la marca de fin de una región, o None si no existe."""
        for index in range(start + 1, len(nodes)):
            if self._marker(nodes[index]) == (name, "end"):
                return index
        return None

    def region(self, name: str, nodes: list[SyntaxTreeNode]) -> list[str]:
        """Sección generada: marcas RST y su contenido."""
        out = [f".. {name}:start", ""]
        view = self._view(nodes)
        content = render_view(view, "rst") if view else ""
        if view is None:
            content = "\n".join(self.blocks(nodes))
        if content.strip():
            out += [*content.split("\n"), ""]
        out.append(f".. {name}:end")
        return out

    def _view(self, nodes: list[SyntaxTreeNode]) -> View | None:
        """Vista de una región sin referencias, o None si no lo es."""
        parts: list[str | GeneratedTable] = []
        for node in nodes:
            if any(child.type == "link" for child in node.walk()):
                return None
            if node.type == "paragraph":
                parts.append(str(node.children[0].content))
            elif node.type == "table":
                self._check_table(node)
                header, rows = self._table_cells(node)
                parts.append(
                    GeneratedTable(
                        tuple(str(c.content) if c else "" for c in header[0]),
                        tuple(
                            tuple(str(c.content) if c else "" for c in row)
                            for row in rows
                        ),
                    )
                )
            else:
                return None
        return View(tuple(parts)) if parts else None

    def block(self, node: SyntaxTreeNode) -> list[str]:
        """Un bloque en RST."""
        handler = getattr(self, f"block_{node.type}", None)
        if handler is None:
            raise self.fail(node, f"unsupported block {node.type}")
        lines: list[str] = handler(node)
        return lines

    def block_heading(self, node: SyntaxTreeNode) -> list[str]:
        """Encabezado con su etiqueta si se cita; el título con la del documento."""
        level = int(node.tag[1])
        out: list[str] = []
        if level == 1 and not self.title_written:
            out += [f".. _{self.root.label(self.source.docname)}:", ""]
            self.title_written = True
        anchor = self.anchor_of[id(node)]
        if (self.source.docname, anchor) in self.root.cited:
            label = self.root.label(self.source.docname, anchor)
            if not self._labelled_by_target(node, label):
                out += [f".. _{label}:", ""]
        title = self.inline(node.children[0])
        if "\n" in title:
            raise self.fail(node, "heading over several lines")
        rule = ADORNMENTS[level] * max(column_width(title), 1)
        out += [rule, title, rule] if level == 1 else [title, rule]
        return out

    def _labelled_by_target(self, node: SyntaxTreeNode, label: str) -> bool:
        """Indica si el encabezado ya tiene esa etiqueta como `(etiqueta)=`."""
        siblings = node.parent.children if node.parent else []
        index = siblings.index(node)
        previous = siblings[index - 1] if index else None
        return (
            previous is not None
            and previous.type == "myst_target"
            and str(previous.content).strip().lower() == label.lower()
        )

    def block_paragraph(self, node: SyntaxTreeNode) -> list[str]:
        """Párrafo; el primer carácter se protege si parece estructura."""
        self._check_pipe_paragraph(node)
        text = self.inline(node.children[0])
        lines = text.split("\n")
        lines[0] = guard_block_start(lines[0])
        return lines

    def _check_pipe_paragraph(self, node: SyntaxTreeNode) -> None:
        """Líneas de tabla sin separador: el verificador ve tabla; MyST, párrafo."""
        raw = str(node.children[0].content).split("\n")
        if all(line.startswith("|") for line in raw):
            raise self.fail(node, "table lines without a separator row (source defect)")

    def block_bullet_list(self, node: SyntaxTreeNode) -> list[str]:
        """Lista de viñetas; la de cabecera se escribe como lista de campos."""
        items = list(node.children)
        if node is self.header_list:
            fields = [item for item in items if self._field(item)]
            rest = [item for item in items if not self._field(item)]
            out = self.field_list(fields)
            if rest:
                if out:
                    out.append("")
                out += self.list_items(rest, node, ordered=False)
            return out
        return self.list_items(items, node, ordered=False)

    def block_ordered_list(self, node: SyntaxTreeNode) -> list[str]:
        """Lista numerada con números explícitos."""
        return self.list_items(list(node.children), node, ordered=True)

    def _field(self, item: SyntaxTreeNode) -> tuple[str, list[SyntaxTreeNode]] | None:
        """Nombre de un campo de cabecera y su contenido en línea."""
        first = item.children[0] if item.children else None
        if first is None or first.type != "paragraph":
            return None
        inline = first.children[0]
        match = FIELD.match(str(inline.content))
        children = list(inline.children)
        while children and children[0].type == "text" and not children[0].content:
            children.pop(0)
        if not match or not children or children[0].type != "strong":
            return None
        if plain(children[0]).rstrip(":").strip() != match.group(1).strip():
            return None
        return match.group(1).strip(), children[1:]

    def field_list(self, items: list[SyntaxTreeNode]) -> list[str]:
        """Lista de campos con el contenido de cada elemento."""
        out: list[str] = []
        for item in items:
            found = self._field(item)
            assert found is not None
            name, rest = found
            value = guard_block_start(self.inline_nodes(rest).strip())
            first = f":{name}: {value}".rstrip()
            value_lines = first.split("\n")
            out.append(value_lines[0])
            out += [f"   {line}" if line else "" for line in value_lines[1:]]
            more = self.blocks(item.children[1:])
            if more:
                out.append("")
                out += [f"   {line}" if line else "" for line in more]
        return out

    def list_items(
        self, items: list[SyntaxTreeNode], node: SyntaxTreeNode, *, ordered: bool
    ) -> list[str]:
        """Elementos de una lista, con el contenido sangrado bajo el marcador."""
        start = int(str(node.attrs.get("start", 1))) if ordered else 0
        rendered = [self.blocks(item.children) for item in items]
        compact = all(
            len(item.children) == 1 and item.children[0].type == "paragraph"
            for item in items
        )
        out: list[str] = []
        for index, lines in enumerate(rendered):
            marker = f"{start + index}. " if ordered else "- "
            if index and not compact:
                out.append("")
            if not lines:
                out.append(marker.rstrip())
                continue
            out.append(marker + lines[0])
            pad = " " * len(marker)
            out += [pad + line if line else "" for line in lines[1:]]
        return out

    def block_table(self, node: SyntaxTreeNode) -> list[str]:
        """Tabla → `list-table` con una fila de encabezado."""
        self._check_table(node)
        header, rows = self._table_cells(node)
        out = [".. list-table::", "   :header-rows: 1", "   :widths: auto", ""]
        for row in header + rows:
            for index, cell in enumerate(row):
                text = self.inline(cell) if cell is not None else ""
                text = guard_block_start(text) if text else ""
                if "\n" in text:
                    raise self.fail(node, "table cell over several lines")
                bullet = "   * -" if index == 0 else "     -"
                out.append(f"{bullet} {text}" if text else bullet)
        return out

    def _table_cells(
        self, node: SyntaxTreeNode
    ) -> tuple[list[list[SyntaxTreeNode | None]], list[list[SyntaxTreeNode | None]]]:
        """Celdas (nodo en línea o None si vacía) del encabezado y del cuerpo."""
        header: list[list[SyntaxTreeNode | None]] = []
        rows: list[list[SyntaxTreeNode | None]] = []
        for part in node.children:
            bucket = header if part.type == "thead" else rows
            for row in part.children:
                bucket.append(
                    [
                        cell.children[0] if cell.children else None
                        for cell in row.children
                    ]
                )
        return header, rows

    def _check_table(self, node: SyntaxTreeNode) -> None:
        """Filas con más celdas que el encabezado: la publicación las recorta."""
        assert node.map is not None
        lines = self.source.text.split("\n")[node.map[0] : node.map[1]]
        width = len(split_cells(lines[0]))
        for offset, line in enumerate(lines[2:], start=3):
            if line.strip() and not line.lstrip().startswith("|"):
                number = node.map[0] + offset
                raise ConversionError(
                    f"{self.source.docname}.md:{number}: text right after a table"
                    " becomes one of its rows; the verifier reads a paragraph"
                    " (source defect)"
                )
            if line.startswith("|") and len(split_cells(line)) > width:
                number = node.map[0] + offset
                raise ConversionError(
                    f"{self.source.docname}.md:{number}: table row with more cells"
                    f" than its header ({len(split_cells(line))} > {width});"
                    " the published page drops them (source defect)"
                )

    def block_fence(self, node: SyntaxTreeNode) -> list[str]:
        """Bloque de código o directiva de MyST."""
        info = str(node.info).strip()
        content = str(node.content)
        if info.startswith("{") and "}" in info:
            name, _, argument = info[1:].partition("}")
            return self.directive(node, name.strip(), argument.strip(), content)
        if info.split(" ")[0] == "mermaid":
            # Como en conf.py: la cabecera --- de Mermaid es su configuración,
            # no opciones de la directiva.
            return [".. mermaid::", "", *self.indent_literal(content)]
        language = info.split(" ")[0]
        head = f".. code-block:: {language}" if language else ".. code-block::"
        return [head, "", *self.indent_literal(content)]

    def block_colon_fence(self, node: SyntaxTreeNode) -> list[str]:
        """`:::{x}` (colon_fence) → la directiva `x`."""
        info = str(node.info).strip()
        if not (info.startswith("{") and "}" in info):
            raise self.fail(node, f"colon fence without a directive: {info!r}")
        name, _, argument = info[1:].partition("}")
        return self.directive(node, name.strip(), argument.strip(), str(node.content))

    def block_code_block(self, node: SyntaxTreeNode) -> list[str]:
        """Bloque de código sangrado."""
        return [".. code-block::", "", *self.indent_literal(str(node.content))]

    @staticmethod
    def indent_literal(content: str) -> list[str]:
        """Contenido literal sangrado tres espacios, sin la línea final."""
        return [
            f"   {line}" if line.strip() else ""
            for line in content.rstrip("\n").split("\n")
        ]

    def directive(
        self, node: SyntaxTreeNode, name: str, argument: str, content: str
    ) -> list[str]:
        """Directiva con sus opciones (`:clave: valor` o YAML) y su contenido."""
        options, body = self._directive_options(node, content)
        head = f".. {name}:: {argument}".rstrip()
        out = [head, *(f"   :{key}: {value}".rstrip() for key, value in options)]
        if name in LITERAL_DIRECTIVES:
            lines = body.strip("\n").split("\n") if body.strip() else []
            if lines:
                out.append("")
                out += [f"   {line}" if line.strip() else "" for line in lines]
            return out
        nested = Writer(self.root, self.source)
        nested.title_written = True
        nested_lines = nested.blocks(parse(body).children)
        if nested_lines:
            out.append("")
            out += [f"   {line}" if line else "" for line in nested_lines]
        return out

    def _directive_options(
        self, node: SyntaxTreeNode, content: str
    ) -> tuple[list[tuple[str, str]], str]:
        """Opciones de una directiva de MyST y el resto de su contenido."""
        lines = content.split("\n")
        options: list[tuple[str, str]] = []
        if lines and lines[0].strip() == "---":
            try:
                end = lines.index("---", 1)
            except ValueError as error:
                raise self.fail(node, "directive options without end") from error
            for line in lines[1:end]:
                key, _, value = line.partition(":")
                options.append((key.strip(), value.strip()))
            return options, "\n".join(lines[end + 1 :])
        index = 0
        while index < len(lines) and re.match(r"^:[\w-]+:", lines[index]):
            key, _, value = lines[index][1:].partition(":")
            options.append((key, value.strip()))
            index += 1
        return options, "\n".join(lines[index:])

    def block_blockquote(self, node: SyntaxTreeNode) -> list[str]:
        """Cita → bloque sangrado."""
        return [f"   {line}" if line else "" for line in self.blocks(node.children)]

    def block_hr(self, _node: SyntaxTreeNode) -> list[str]:
        """Separador → transición."""
        return ["----"]

    def block_html_block(self, node: SyntaxTreeNode) -> list[str]:
        """Marca de sección generada o comentario; otro HTML se rehúsa."""
        text = str(node.content).strip()
        marker = MARKER.match(text)
        if marker:
            return [f".. {marker.group(1)}:{marker.group(2)}"]
        comment = COMMENT.match(text)
        if comment:
            body = comment.group(1).strip().split("\n")
            return [f".. {body[0]}".rstrip(), *(f"   {line}" for line in body[1:])]
        raise self.fail(node, "HTML block")

    def block_myst_target(self, node: SyntaxTreeNode) -> list[str]:
        """`(etiqueta)=` → `.. _etiqueta:`."""
        return [f".. _{str(node.content).strip()}:"]

    def block_myst_line_comment(self, node: SyntaxTreeNode) -> list[str]:
        """`% comentario` → comentario RST."""
        return [f".. {str(node.content).strip()}".rstrip()]

    # En línea ------------------------------------------------------------------

    def inline(self, node: SyntaxTreeNode) -> str:
        """Texto en línea de un nodo `inline`."""
        return self.inline_nodes(node.children)

    def inline_nodes(self, nodes: list[SyntaxTreeNode]) -> str:
        """Texto en línea de una secuencia de nodos."""
        atoms: list[_Atom] = []
        for node in nodes:
            atoms += self.atoms(node)
        return join_atoms(atoms)

    def atoms(self, node: SyntaxTreeNode) -> list[_Atom]:
        """Fragmentos de un nodo en línea."""
        kind = node.type
        if kind == "text":
            return [_Atom(escape_text(str(node.content)), markup=False)]
        if kind == "softbreak":
            return [_Atom("\n", markup=False)]
        if kind == "code_inline":
            return self.literal(node)
        if kind in ("strong", "em"):
            return self.emphasis(node, "**" if kind == "strong" else "*")
        if kind == "link":
            return [_Atom(self.link(node), markup=True)]
        if kind == "myst_role":
            return [_Atom(self.role(node), markup=True)]
        if kind == "html_inline" and COMMENT.match(str(node.content).strip()):
            return []
        raise self.fail(self._block_of(node), f"unsupported inline {kind}")

    @staticmethod
    def _block_of(node: SyntaxTreeNode) -> SyntaxTreeNode | None:
        """Primer antecesor con línea conocida."""
        current: SyntaxTreeNode | None = node
        while current is not None and not current.map:
            current = current.parent
        return current

    def literal(self, node: SyntaxTreeNode) -> list[_Atom]:
        """Código en línea; los espacios de sus extremos quedan fuera.

        RST no admite un literal que empiece o termine con espacio: el espacio
        se escribe como texto junto al literal (el texto visible es el mismo).
        """
        content = str(node.content)
        stripped = content.strip()
        if not stripped:
            raise self.fail(self._block_of(node), f"inline code {content!r}")
        # Un literal con `` no cabe entre ``: se usa el rol literal, escapado.
        literal = (
            ":literal:`" + re.sub(r"([\\`])", r"\\\1", stripped) + "`"
            if "``" in stripped or stripped.endswith("`")
            else f"``{stripped}``"
        )
        leading = content[: len(content) - len(content.lstrip())]
        trailing = content[len(content.rstrip()) :]
        return [
            _Atom(leading, markup=False),
            _Atom(literal, markup=True),
            _Atom(trailing, markup=False),
        ]

    def emphasis(self, node: SyntaxTreeNode, mark: str) -> list[_Atom]:
        """Negrita o cursiva; las marcas interiores pasan a texto (RST no anida).

        Un enlace dentro de la negrita o la cursiva se conserva como enlace
        entre dos tramos marcados: se pierde el realce del texto del enlace,
        no la referencia.
        """
        atoms: list[_Atom] = []
        run: list[SyntaxTreeNode] = []
        for child in [*node.children, None]:
            if child is not None and not any(n.type == "link" for n in child.walk()):
                run.append(child)
                continue
            atoms += self._marked(
                "".join(escaped_plain(n) for n in run), mark, escaped=True
            )
            run = []
            if child is not None:
                links_inside = [n for n in child.walk() if n.type == "link"]
                if child.type != "link" and len(links_inside) != 1:
                    raise self.fail(self._block_of(child), "nested links in emphasis")
                atoms.append(_Atom(self.link(links_inside[0]), markup=True))
        return atoms

    @staticmethod
    def _marked(text: str, mark: str, *, escaped: bool = False) -> list[_Atom]:
        """Tramo marcado con los espacios de sus extremos fuera de la marca.

        Con ``escaped`` el texto ya viene escapado (``escaped_plain``).
        """
        escape = (lambda value: value) if escaped else escape_text
        stripped = text.strip()
        if not stripped:
            return [_Atom(escape(text), markup=False)]
        leading = text[: len(text) - len(text.lstrip())]
        trailing = text[len(text.rstrip()) :]
        return [
            _Atom(leading, markup=False),
            _Atom(f"{mark}{escape(stripped)}{mark}", markup=True),
            _Atom(trailing, markup=False),
        ]

    def link(self, node: SyntaxTreeNode) -> str:
        """Enlace → rol de Sphinx o enlace externo anónimo."""
        href = str(node.attrs.get("href", ""))
        text = plain(node).strip()
        target = self.root.resolve(self.source.docname, href)
        shown = escape_role_text(text)
        if target.kind == "external":
            return f"`{shown or escape_role_text(href)} <{href}>`__"
        if target.kind == "section":
            value = self.root.label(target.docname, target.anchor)
            return f":ref:`{shown} <{value}>`" if shown else f":ref:`{value}`"
        if target.kind == "label":
            return (
                f":ref:`{shown} <{target.value}>`"
                if shown
                else f":ref:`{target.value}`"
            )
        role = "doc" if target.kind == "doc" else "download"
        return (
            f":{role}:`{shown} <{target.value}>`"
            if shown
            else f":{role}:`{target.value}`"
        )

    def role(self, node: SyntaxTreeNode) -> str:
        """Rol de MyST (`{ref}`…``) → el mismo rol en RST."""
        name = str(node.meta.get("name", ""))
        if name not in CROSS_ROLES:
            raise self.fail(self._block_of(node), f"unsupported role {name}")
        return f":{name}:`{node.content}`"


@dataclass
class Plan:
    """Cambios de una conversión: documentos nuevos, retirados y adaptados."""

    written: dict[Path, str] = field(default_factory=dict)
    removed: list[Path] = field(default_factory=list)


def _replacements(root: Root, source: Source) -> dict[str, str]:
    """Destinos nuevos de los enlaces de un Markdown a documentos convertidos."""
    replacements: dict[str, str] = {}
    for _, href in links(source.tree):
        try:
            target = root.resolve(source.docname, href)
        except ConversionError:
            continue
        if target.docname not in root.converting:
            continue
        # markdown-it codifica el destino (`%C3%B3`); el texto, no.
        key = unquote(href)
        if target.kind == "section":
            replacements[key] = f"#{root.label(target.docname, target.anchor)}"
        elif target.kind == "doc":
            folder = posixpath.dirname(source.docname)
            replacements[key] = f"{posixpath.relpath(target.docname, folder)}.rst"
    return replacements


def _relink_lines(lines: list[str], replacements: dict[str, str]) -> None:
    """Sustituye los destinos de los enlaces fuera de bloques de código."""

    def replace(match: re.Match[str]) -> str:
        return f"]({replacements.get(unquote(match.group(1)), match.group(1))})"

    fenced = False
    for number, line in enumerate(lines):
        if re.match(r"^\s*(```|~~~)", line):
            fenced = not fenced
        elif not fenced:
            lines[number] = re.sub(r"\]\(([^)\s]+)\)", replace, line)


def _relink_markdown(root: Root, source: Source) -> str:
    """Documento Markdown que queda: enlaces a convertidos y etiquetas citadas."""
    lines = source.text.split("\n")
    _relink_lines(lines, _replacements(root, source))
    inserts: list[tuple[int, str]] = []
    for node, anchor in heading_anchors(source.tree):
        cited = (source.docname, anchor) in root.cited
        if not cited or node.map is None:
            continue
        if not _cited_from_converted(root, source.docname, anchor):
            continue
        label = root.label(source.docname, anchor)
        previous = lines[node.map[0] - 2] if node.map[0] >= 2 else ""
        if previous.strip() != f"({label})=":
            inserts.append((node.map[0], f"({label})="))
    for line_index, text in sorted(inserts, reverse=True):
        lines[line_index:line_index] = [text, ""]
    return "\n".join(lines)


def _cited_from_converted(root: Root, docname: str, anchor: str) -> bool:
    """Indica si una sección se cita desde un documento convertido."""
    for converted in root.converting:
        for target in root.targets(root.sources[converted]):
            if target.kind == "section" and (target.docname, target.anchor) == (
                docname,
                anchor,
            ):
                return True
    return False


def _relink_referrer(base: Path, referrer: Path, root: Root) -> str:
    """Archivo fuera de la raíz: `ruta.md` → `ruta.rst` de los convertidos."""
    text = referrer.read_text("utf-8")

    def replace(match: re.Match[str]) -> str:
        href = match.group(1)
        path_text, _, fragment = href.partition("#")
        if SCHEME.match(href) or not path_text.endswith(".md"):
            return match.group(0)
        destination = (referrer.parent / unquote(path_text)).resolve()
        if not destination.is_relative_to(base.resolve()):
            return match.group(0)
        docname = destination.relative_to(base.resolve()).with_suffix("").as_posix()
        if docname not in root.converting:
            return match.group(0)
        if fragment:
            raise ConversionError(
                f"{referrer.name}: anchor in a link to a converted document {href}"
            )
        return f"]({path_text[:-3]}.rst)"

    return re.sub(r"\]\(([^)\s]+)\)", replace, text)


def _docnames(base: Path, paths: list[Path] | None) -> list[str]:
    """Documentos Markdown pedidos (relativos a la raíz documental).

    Un documento ya convertido (existe su `.rst`) se omite: la conversión es
    idempotente.
    """
    candidates = sorted(base.rglob("*.md")) if paths is None else paths
    docnames = []
    for path in candidates:
        full = path if path.is_absolute() else base / path
        converted = full.with_suffix(".rst").exists() and not full.exists()
        if full.suffix == ".rst" or (full.suffix == ".md" and converted):
            continue
        if full.suffix != ".md" or not full.is_file():
            raise ConversionError(f"{path}: not a Markdown document of the root")
        docname = full.resolve().relative_to(base.resolve()).with_suffix("").as_posix()
        docnames.append(docname)
    return docnames


def _write_converted(root: Root, result: "Plan") -> None:
    """Texto RST de los documentos del lote; todos los problemas juntos."""
    problems: list[str] = []
    for docname in sorted(root.converting):
        source = root.sources[docname]
        try:
            text = Writer(root, source).render()
        except ConversionError as error:
            problems.append(str(error))
            continue
        result.written[source.path.with_suffix(".rst")] = text
        result.removed.append(source.path)
    if problems:
        raise ConversionError("\n".join(problems))


def plan(
    base: Path,
    paths: list[Path] | None,
    scheme: LabelScheme,
    referrers: list[Path],
) -> "Plan":
    """Calcula la conversión sin escribir nada; error si no es posible."""
    docnames = _docnames(base, paths)
    root = Root(base, [], scheme)
    own = [d for d in docnames if not root.is_third_party(d)]
    if paths is not None and len(own) != len(docnames):
        excluded = sorted(set(docnames) - set(own))
        raise ConversionError(f"third-party material is not converted: {excluded}")
    root.converting = set(own)
    if root.problems:
        raise ConversionError("\n".join(sorted(set(root.problems))))
    _check_labels(root)
    result = Plan()
    _write_converted(root, result)
    for docname, source in sorted(root.sources.items()):
        if docname not in root.converting:
            updated = _relink_markdown(root, source)
            if updated != source.text:
                result.written[source.path] = updated
    for referrer in (r for r in referrers if r.is_file()):
        updated = _relink_referrer(base, referrer, root)
        if updated != referrer.read_text("utf-8"):
            result.written[referrer] = updated
    return result


def _check_labels(root: Root) -> None:
    """Las etiquetas nuevas no pueden repetirse ni chocar con las existentes.

    Una etiqueta de sección que ya existe es la que un lote anterior puso con
    el mismo esquema (`(etiqueta)=`): se reutiliza.
    """
    owners: dict[str, set[str]] = {}
    for docname in root.converting:
        owners.setdefault(root.label(docname).lower(), set()).add(docname)
    for docname, anchor in root.cited:
        label = root.label(docname, anchor).lower()
        owners.setdefault(label, set()).add(f"{docname}#{anchor}")
    problems = [
        f"label {label} for {', '.join(sorted(found))}"
        for label, found in sorted(owners.items())
        if len(found) > 1
    ]
    problems += [
        f"label {root.label(docname).lower()} already defined"
        for docname in sorted(root.converting)
        if root.label(docname).lower() in root.global_labels
    ]
    if problems:
        raise ConversionError("\n".join(problems))


def apply(result: Plan) -> None:
    """Escribe los documentos y retira los Markdown convertidos."""
    for path, text in sorted(result.written.items()):
        path.write_text(text, "utf-8")
    for path in sorted(result.removed):
        path.unlink()


def main(argv: list[str] | None = None) -> int:
    """Convierte: 0 hecho o nada que hacer, 2 rehusado sin escribir nada."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--documentation-root", type=Path, default=DOCUMENTATION_ROOT)
    parser.add_argument("--paths", type=Path, nargs="+")
    parser.add_argument("--referrer", type=Path, nargs="*")
    parser.add_argument(
        "--label-scheme",
        default="tools.documentation.convert_markdown:slug_label",
    )
    parser.add_argument("--dry-run", action="store_true")
    arguments = parser.parse_args(argv)
    root = arguments.root.resolve()
    base = root / arguments.documentation_root
    if not base.is_dir():
        print(f"{arguments.documentation_root}: canonical input missing")
        print("conversion: REFUSED (nothing written)")
        return REFUSED
    referrers = (
        [root / "README.md"]
        if arguments.referrer is None
        else [root / path for path in arguments.referrer]
    )
    try:
        result = plan(
            base, arguments.paths, load_scheme(arguments.label_scheme), referrers
        )
    except ConversionError as error:
        print(error)
        print("conversion: REFUSED (nothing written)")
        return REFUSED
    for path in sorted(result.removed):
        print(f"convert {path.relative_to(root).as_posix()}")
    adapted = sorted(
        set(result.written) - {p.with_suffix(".rst") for p in result.removed}
    )
    for path in adapted:
        print(f"adapt {path.relative_to(root).as_posix()}")
    if not arguments.dry_run:
        apply(result)
    print(
        f"conversion: {len(result.removed)} converted, {len(adapted)} adapted"
        + (" (dry run)" if arguments.dry_run else "")
    )
    return PASS


if __name__ == "__main__":
    sys.exit(main())
