"""Inventario por elemento de una referencia, con su estado de investigación.

Lee un CSV de disposiciones (una fila por archivo: ruta, área, categoría,
profundidad, estado, aplicabilidad, relación) y comprueba que corresponda uno a
uno con los archivos versionados del commit de referencia bajo las raíces
indicadas. Si corresponde, escribe el inventario en RST con el resumen por área
y estado y la tabla completa.

Uso, desde la raíz del repositorio:

    uv run python -m tools.research.reference_inventory
        --repository /ruta/al/clon --commit SHA --root source
        --scope base-cognitiva --scope normativa
        --data doc/knowledge-base/research/kaupamex-inventory.csv
        --output doc/knowledge-base/research/kaupamex-inventory.rst

Salidas: 0 si el CSV corresponde a la población; 1 si falta o sobra algún
elemento, o si un estado es desconocido; 2 (sin veredicto) si no se puede leer
la referencia o la población está vacía, o si `--output` no es un `.rst` (la
salida en Markdown se retiró en la 1.4.0). Si el documento de salida contiene
las marcas de la sección generada `reference-inventory` (comentarios `.. …`),
solo reescribe lo que hay entre ellas, con `generated_sections.py`. No es
código de producción.
"""

import argparse
import csv
import subprocess
import sys
from collections import Counter
from pathlib import Path

from tools.documentation.generated_sections import (
    GeneratedTable,
    UnsupportedOutputError,
    View,
    markers,
    render_view,
    replace_between_markers,
    require_rst,
)

STATES = (
    "NOT_EXAMINED",
    "PARTIALLY_EXAMINED",
    "EXAMINED",
    "RECONCILED",
    "QUALIFIED",
    "EXCLUDED",
    "BLOCKED",
)
REFUSED = 2


def population(
    repository: Path, commit: str, root: str, scopes: list[str]
) -> list[str]:
    """Rutas versionadas bajo las raíces, relativas a `root`."""
    result = subprocess.run(
        ["git", "-C", str(repository), "ls-tree", "-r", "--name-only", commit, "--"]
        + [f"{root}/{scope}" for scope in scopes],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        raise OSError(result.stderr.strip() or "git ls-tree failed")
    return [path.removeprefix(f"{root}/") for path in result.stdout.split()]


def correspondence_problems(
    expected: list[str], rows: list[dict[str, str]]
) -> list[str]:
    """Elementos sin fila, filas sin elemento, duplicados y estados desconocidos."""
    listed = Counter(row["path"] for row in rows)
    problems = [f"missing row: {path}" for path in sorted(set(expected) - set(listed))]
    problems += [
        f"not in the reference: {path}" for path in sorted(set(listed) - set(expected))
    ]
    problems += [
        f"listed {n} times: {path}" for path, n in sorted(listed.items()) if n > 1
    ]
    problems += [
        f"unknown state {row['state']!r}: {row['path']}"
        for row in rows
        if row["state"] not in STATES
    ]
    return problems


def render(rows: list[dict[str, str]], commit: str) -> View:
    """Resumen por área y estado y tabla completa."""
    areas = sorted({row["area"] for row in rows})
    counts = Counter((row["area"], row["state"]) for row in rows)
    used = [state for state in STATES if any(row["state"] == state for row in rows)]
    summary_rows = [
        (
            area,
            str(sum(counts[(area, s)] for s in STATES)),
            *(str(counts[(area, s)]) for s in used),
        )
        for area in areas
    ]
    summary_rows.append(
        (
            "**Total**",
            f"**{len(rows)}**",
            *(str(sum(counts[(a, s)] for a in areas)) for s in used),
        )
    )
    header = (
        "Elemento",
        "Área",
        "Categoría",
        "Profundidad",
        "Estado",
        "Aplicabilidad",
        "Relación con ehangor",
    )
    table_rows = tuple(
        (
            f"`{row['path']}`",
            row["area"],
            row["category"],
            row["depth"],
            f"`{row['state']}`",
            row["applicability"],
            row["relation"],
        )
        for row in sorted(rows, key=lambda r: r["path"])
    )
    return View(
        (
            f"Commit `{commit}`. Elementos: **{len(rows)}**.",
            GeneratedTable(
                ("Área", "Total", *(f"`{s}`" for s in used)), tuple(summary_rows)
            ),
            GeneratedTable(header, table_rows),
        )
    )


NAME = "reference-inventory"


def write_output(path: Path, view: View) -> None:
    """Escribe la vista entre las marcas del documento RST, o el archivo completo."""
    content = render_view(view)
    text = path.read_text("utf-8") if path.exists() else ""
    replaced = replace_between_markers(text, markers(NAME), content)
    path.write_text(replaced if replaced is not None else content + "\n", "utf-8")


def main() -> int:
    """Comprueba la correspondencia y escribe el inventario."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repository", type=Path, required=True)
    parser.add_argument("--commit", required=True)
    parser.add_argument("--root", default="source")
    parser.add_argument("--scope", action="append", required=True)
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    arguments = parser.parse_args()
    try:
        if arguments.output:
            require_rst(arguments.output)
    except UnsupportedOutputError as error:
        print(f"REFUSED: {error}")
        return REFUSED
    try:
        expected = population(
            arguments.repository, arguments.commit, arguments.root, arguments.scope
        )
    except OSError as error:
        print(f"REFUSED: cannot read the reference ({error})")
        return REFUSED
    if not expected:
        print("REFUSED: empty population")
        return REFUSED
    with arguments.data.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    problems = correspondence_problems(expected, rows)
    for problem in problems:
        print(problem)
    print(f"population: {len(expected)}; rows: {len(rows)}; problems: {len(problems)}")
    if problems:
        return 1
    if arguments.output:
        write_output(arguments.output, render(rows, arguments.commit))
    return 0


if __name__ == "__main__":
    sys.exit(main())
