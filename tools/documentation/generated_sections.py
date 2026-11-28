"""Secciones generadas entre marcas de un documento Markdown o RST.

Una sección generada es una vista derivada de fuentes canónicas: se publica
entre dos marcas y un verificador la compara con la calculada. Con `write`, la
reescribe; sin él, informa la diferencia. Nunca toca el texto fuera de las
marcas. Las vistas no son autoridad: quien las cambia a mano pierde el cambio
en la siguiente regeneración.

Marcas según el formato del documento (estándar de representación RST, §14):

- Markdown: `<!-- nombre:start -->` y `<!-- nombre:end -->`.
- reStructuredText: los comentarios `.. nombre:start` y `.. nombre:end`, cada
  uno separado del contenido por una línea en blanco.

Una vista (`View`) es una secuencia de párrafos y tablas; `render_view` la
escribe en el formato del documento de destino: tablas con barras en Markdown
y `list-table` con una fila de encabezado en RST. El resultado es determinista:
la misma vista da siempre el mismo texto. Las celdas pueden ser texto en
línea de Markdown (`str`, como lo escriben los generadores) o `Inline` leído
de un documento de cualquier formato; al cambiar de formato se convierten el
código, la negrita y la cursiva, y las referencias se reducen a su texto.

La reescritura entre marcas es la misma para los verificadores con `--write`
y para los generadores de matrices (`document_disposition.py`,
`reference_inventory.py`): `replace_between_markers`.
"""

from dataclasses import dataclass, field
from pathlib import Path

from tools.documentation.document_structure import (
    MARKDOWN,
    RST,
    Inline,
    markdown_inline,
    render_inline,
)

Cell = str | Inline


def format_of(path: Path) -> str:
    """Formato de un documento por su sufijo."""
    return RST if path.suffix == ".rst" else MARKDOWN


def markers(name: str, format: str = MARKDOWN) -> tuple[str, str]:
    """Marcas de inicio y fin de la sección `name` en un formato."""
    if format == RST:
        return f".. {name}:start", f".. {name}:end"
    return f"<!-- {name}:start -->", f"<!-- {name}:end -->"


def marked_rows(text: str, name: str) -> list[list[str]] | None:
    """Celdas de las filas de datos de una tabla Markdown entre marcadores.

    None si faltan los marcadores; las dos primeras filas (encabezado y
    separador) no se devuelven. Los verificadores que leen documentos de los
    dos formatos usan las regiones de `DocumentStructure`.
    """
    start, end = markers(name)
    if start not in text or end not in text:
        return None
    table = text.split(start, 1)[1].split(end, 1)[0]
    rows = [
        [cell.strip() for cell in line.strip().strip("|").split("|")]
        for line in table.splitlines()
        if line.startswith("|")
    ]
    return [row for row in rows[2:] if row]


@dataclass(frozen=True, slots=True)
class GeneratedTable:
    """Tabla de una vista: encabezado y filas."""

    header: tuple[Cell, ...]
    rows: tuple[tuple[Cell, ...], ...]


@dataclass(frozen=True, slots=True)
class View:
    """Vista generada: párrafos (`str` o `Inline`) y tablas, en orden."""

    parts: tuple[Cell | GeneratedTable, ...] = field(default_factory=tuple)


def _cell(value: Cell, format: str) -> str:
    """Texto de una celda o un párrafo en el formato de destino."""
    if isinstance(value, Inline):
        text = render_inline(value, format)
        return text.replace("|", "\\|") if format == MARKDOWN else text
    if format == MARKDOWN:
        return value
    return render_inline(markdown_inline(value), RST)


def _markdown_table(table: GeneratedTable) -> list[str]:
    """Tabla con barras."""
    lines = [
        "| " + " | ".join(_cell(c, MARKDOWN) for c in table.header) + " |",
        "|" + "---|" * len(table.header),
    ]
    lines += [
        "| " + " | ".join(_cell(c, MARKDOWN) for c in row) + " |" for row in table.rows
    ]
    return lines


def _rst_table(table: GeneratedTable) -> list[str]:
    """`list-table` con una fila de encabezado."""
    lines = [".. list-table::", "   :header-rows: 1", "   :widths: auto", ""]
    for row in (table.header, *table.rows):
        for index, value in enumerate(row):
            text = _cell(value, RST)
            bullet = "   * -" if index == 0 else "     -"
            lines.append(f"{bullet} {text}" if text else bullet)
    return lines


def render_view(view: View, format: str) -> str:
    """Texto de una vista en un formato, sin línea final."""
    lines: list[str] = []
    for index, part in enumerate(view.parts):
        if index:
            lines.append("")
        if isinstance(part, GeneratedTable):
            lines += _rst_table(part) if format == RST else _markdown_table(part)
        else:
            lines.append(_cell(part, format))
    return "\n".join(lines)


def replace_between_markers(
    text: str, section: tuple[str, str], content: str, format: str = MARKDOWN
) -> str | None:
    """Texto con `content` entre las marcas, o None si falta alguna."""
    start, end = section
    if start not in text or end not in text:
        return None
    before, rest = text.split(start, 1)
    after = rest.split(end, 1)[1]
    gap = "\n\n" if format == RST else "\n"
    return f"{before}{start}{gap}{content.rstrip(chr(10))}{gap}{end}{after}"


def published(text: str, section: tuple[str, str]) -> str | None:
    """Contenido publicado entre las marcas, sin espacios de los extremos."""
    start, end = section
    if start not in text or end not in text:
        return None
    return text.split(start, 1)[1].split(end, 1)[0].strip()


def _name(start: str) -> str:
    """Nombre de una sección por su marca de inicio."""
    if start.startswith("<!--"):
        return start.split()[1].split(":")[0]
    return start.removeprefix(".. ").split(":")[0]


def generated_section_problems(
    root: Path, relative: Path, section: tuple[str, str], expected: str, *, write: bool
) -> list[str]:
    """Diferencias entre una sección generada publicada y la calculada."""
    path = root / relative
    text = path.read_text("utf-8")
    name = _name(section[0])
    current = published(text, section)
    if current is None:
        return [f"{relative.as_posix()}: missing {name} markers"]
    if current == expected.strip():
        return []
    if write:
        format = RST if section[0].startswith("..") else MARKDOWN
        replaced = replace_between_markers(text, section, expected, format)
        assert replaced is not None
        path.write_text(replaced, "utf-8")
        return []
    return [f"{relative.as_posix()}: {name} is out of date (run with --write)"]


def view_problems(
    root: Path, relative: Path, name: str, view: View, *, write: bool
) -> list[str]:
    """Vista publicada frente a la calculada, en el formato del documento."""
    format = format_of(relative)
    return generated_section_problems(
        root, relative, markers(name, format), render_view(view, format), write=write
    )
