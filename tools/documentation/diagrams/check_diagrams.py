"""Control de frescura de los diagramas PlantUML, sin Java (DN-08).

Recorre la raíz documental y, por cada fuente `.puml`, comprueba que su SVG
hermano existe, es un SVG válido, no es una imagen de error de PlantUML,
corresponde a la fuente (fuente incrustada y SHA-256 del sello) y se generó con
la versión de PlantUML, el JAR y la disposición fijados
(`tools/documentation/diagrams/plantuml.py`). Informa también de los SVG de
PlantUML que ya no tienen fuente. La salida de la construcción (`_build/`,
excluida de Git y de Sphinx) no se examina: sus SVG son copias sin fuente
hermana. No ejecuta Java ni Graphviz: la
construcción de Sphinx y este control solo leen archivos.

Uso, desde la raíz del repositorio:

    uv run python -m tools.documentation.diagrams.check_diagrams [--root RAÍZ]

Salidas: 0 si cada fuente tiene su SVG válido y al día (también con cero
fuentes: no hay obligación de tener diagramas PlantUML; se informa el
número); 1 si hay algún problema (se lista cada archivo con su causa); 2 (sin
veredicto) si la raíz no existe o no es una carpeta. Para regenerar:
`uv run python -m tools.documentation.diagrams.render_diagrams`.
"""

import argparse
import sys
from collections.abc import Sequence
from pathlib import Path

from tools.documentation.diagrams.plantuml import (
    SOURCE_SUFFIX,
    SVG_SUFFIX,
    diagram_problems,
    plantuml_svgs_without_source,
)
from tools.documentation.layout import DOCUMENTATION_ROOT

PASS, FAIL, REFUSED = 0, 1, 2
BUILD_DIRECTORY = "_build"


def documentation_files(root: Path, suffix: str) -> list[Path]:
    """Archivos con ese sufijo bajo root, fuera de la salida de la construcción."""
    return sorted(
        path
        for path in root.rglob(f"*{suffix}")
        if BUILD_DIRECTORY not in path.relative_to(root).parts[:1]
    )


def find_problems(root: Path) -> tuple[int, dict[Path, list[str]]]:
    """Número de fuentes y problemas por archivo (relativo a root)."""
    sources = documentation_files(root, SOURCE_SUFFIX)
    problems: dict[Path, list[str]] = {}
    for source in sources:
        found = diagram_problems(source)
        if found:
            problems[source.relative_to(root)] = found
    for orphan in plantuml_svgs_without_source(documentation_files(root, SVG_SUFFIX)):
        problems[orphan.relative_to(root)] = [
            f"PlantUML SVG without its {SOURCE_SUFFIX} source"
        ]
    return len(sources), problems


def main(arguments: Sequence[str] | None = None) -> int:
    """Punto de entrada; devuelve el código de salida."""
    parser = argparse.ArgumentParser(description=__doc__.partition("\n")[0])
    parser.add_argument("--root", type=Path, default=DOCUMENTATION_ROOT)
    options = parser.parse_args(arguments)
    root: Path = options.root
    if not root.is_dir():
        print(f"error: {root} is not a folder", file=sys.stderr)
        return REFUSED
    count, problems = find_problems(root)
    for path, causes in sorted(problems.items()):
        for cause in causes:
            print(f"{path.as_posix()}: {cause}")
    print(f"{count} PlantUML source(s), {len(problems)} file(s) with problems")
    return FAIL if problems else PASS


if __name__ == "__main__":
    sys.exit(main())
