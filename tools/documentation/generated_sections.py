"""Secciones generadas entre marcadores de un documento Markdown.

Una sección generada es una vista derivada de fuentes canónicas: se publica
entre `<!-- nombre:start -->` y `<!-- nombre:end -->` y un verificador la
compara con la calculada. Con `write`, la reescribe; sin él, informa la
diferencia. Nunca toca el texto fuera de los marcadores.
"""

from pathlib import Path


def markers(name: str) -> tuple[str, str]:
    """Marcadores de inicio y fin de la sección `name`."""
    return f"<!-- {name}:start -->", f"<!-- {name}:end -->"


def marked_rows(text: str, name: str) -> list[list[str]] | None:
    """Celdas de las filas de datos de una tabla entre marcadores.

    None si faltan los marcadores; las dos primeras filas (encabezado y
    separador) no se devuelven.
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


def generated_section_problems(
    root: Path, relative: Path, section: tuple[str, str], expected: str, *, write: bool
) -> list[str]:
    """Diferencias entre una sección generada publicada y la calculada."""
    path = root / relative
    text = path.read_text("utf-8")
    start, end = section
    name = start.split()[1].split(":")[0]
    if start not in text or end not in text:
        return [f"{relative.as_posix()}: missing {name} markers"]
    before, rest = text.split(start, 1)
    published, after = rest.split(end, 1)
    if published.strip() == expected:
        return []
    if write:
        path.write_text(f"{before}{start}\n{expected}\n{end}{after}", "utf-8")
        return []
    return [f"{relative.as_posix()}: {name} is out of date (run with --write)"]
