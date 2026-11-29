"""Secciones generadas entre marcas de un documento RST.

Una sección generada es una vista derivada de fuentes canónicas: se publica
entre dos marcas y un verificador la compara con la calculada. Con `write`, la
reescribe; sin él, informa la diferencia. Nunca toca el texto fuera de las
marcas. Las vistas no son autoridad: quien las cambia a mano pierde el cambio
en la siguiente regeneración.

Marcas (estándar de representación RST, §14): los comentarios
`.. nombre:start` y `.. nombre:end`, cada uno separado del contenido por una
línea en blanco.

Una vista (`View`) es una secuencia de párrafos y tablas; `render_view` la
escribe con `list-table` y una fila de encabezado. El resultado es
determinista: la misma vista da siempre el mismo texto. Las celdas pueden ser
`Inline` leído de un documento o `str` con la notación en línea de los valores
calculados (``markdown_inline``: código entre comillas invertidas, negrita y
cursiva con asteriscos, la que usan los generadores y los campos del CSV de la
matriz de disposición); al escribirlas se convierten a RST y las referencias se
reducen a su texto. La salida en Markdown se retiró en la 1.4.0 (§130): ningún
documento de destino está en Markdown.

La reescritura entre marcas es la misma para los verificadores con `--write`
y para los generadores de matrices (`document_disposition.py`,
`reference_inventory.py`): `replace_between_markers`.
"""

from dataclasses import dataclass, field
from pathlib import Path

from tools.documentation.document_structure import (
    Inline,
    markdown_inline,
    render_rst,
)

Cell = str | Inline


class UnsupportedOutputError(Exception):
    """El documento de destino de una vista no es RST."""


def require_rst(path: Path) -> None:
    """Rehúsa un documento de destino que no sea `.rst`."""
    if path.suffix != ".rst":
        raise UnsupportedOutputError(f"{path}: generated views are written in .rst")


def markers(name: str) -> tuple[str, str]:
    """Marcas de inicio y fin de la sección `name`."""
    return f".. {name}:start", f".. {name}:end"


@dataclass(frozen=True, slots=True)
class GeneratedTable:
    """Tabla de una vista: encabezado y filas."""

    header: tuple[Cell, ...]
    rows: tuple[tuple[Cell, ...], ...]


@dataclass(frozen=True, slots=True)
class View:
    """Vista generada: párrafos (`str` o `Inline`) y tablas, en orden."""

    parts: tuple[Cell | GeneratedTable, ...] = field(default_factory=tuple)


def _cell(value: Cell) -> str:
    """Texto RST de una celda o un párrafo."""
    if isinstance(value, Inline):
        return render_rst(value)
    return render_rst(markdown_inline(value))


def _rst_table(table: GeneratedTable) -> list[str]:
    """`list-table` con una fila de encabezado."""
    lines = [".. list-table::", "   :header-rows: 1", "   :widths: auto", ""]
    for row in (table.header, *table.rows):
        for index, value in enumerate(row):
            text = _cell(value)
            bullet = "   * -" if index == 0 else "     -"
            lines.append(f"{bullet} {text}" if text else bullet)
    return lines


def render_view(view: View) -> str:
    """Texto RST de una vista, sin línea final."""
    lines: list[str] = []
    for index, part in enumerate(view.parts):
        if index:
            lines.append("")
        if isinstance(part, GeneratedTable):
            lines += _rst_table(part)
        else:
            lines.append(_cell(part))
    return "\n".join(lines)


def replace_between_markers(
    text: str, section: tuple[str, str], content: str
) -> str | None:
    """Texto con `content` entre las marcas, o None si falta alguna."""
    start, end = section
    if start not in text or end not in text:
        return None
    before, rest = text.split(start, 1)
    after = rest.split(end, 1)[1]
    gap = "\n\n"
    return f"{before}{start}{gap}{content.rstrip(chr(10))}{gap}{end}{after}"


def published(text: str, section: tuple[str, str]) -> str | None:
    """Contenido publicado entre las marcas, sin espacios de los extremos."""
    start, end = section
    if start not in text or end not in text:
        return None
    return text.split(start, 1)[1].split(end, 1)[0].strip()


def _name(start: str) -> str:
    """Nombre de una sección por su marca de inicio."""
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
        replaced = replace_between_markers(text, section, expected)
        assert replaced is not None
        path.write_text(replaced, "utf-8")
        return []
    return [f"{relative.as_posix()}: {name} is out of date (run with --write)"]


def view_problems(
    root: Path, relative: Path, name: str, view: View, *, write: bool
) -> list[str]:
    """Vista publicada frente a la calculada (documento RST)."""
    require_rst(relative)
    return generated_section_problems(
        root, relative, markers(name), render_view(view), write=write
    )
