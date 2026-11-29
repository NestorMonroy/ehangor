"""Matriz de disposición documental: una fila por archivo de la documentación.

Lee un CSV con los campos que decide una persona (ruta, responsabilidad,
autoridad, estado, disposición, destino, conversión, justificación, riesgos,
pruebas) y
comprueba que corresponda uno a uno con los archivos de la raíz documental
(versionados o nuevos sin ignorar). Calcula los campos que se pueden medir:
formato, referencias entrantes y salientes (`:doc:` y enlaces relativos de los
documentos RST, más los enlaces relativos de README.md y de los Markdown de
third_party/, que no son documentación) y dependencias (otros
archivos versionados que citan la ruta completa). Si todo corresponde, escribe
el resumen y la tabla.

Uso, desde la raíz del repositorio:

    uv run python -m tools.documentation.document_disposition
        --data doc/engineering/document-disposition.csv
        --output doc/engineering/document-disposition.rst

Salidas: 0 si el CSV corresponde a la población y cada fila es válida; 1 si
falta o sobra un archivo, una disposición o una conversión es desconocida, la
conversión no concuerda con el sufijo del destino (`CONVERTED` ⇒ origen y
destino `.rst`; `NONE` ⇒ mismo sufijo) o falta un dato obligatorio; 2 (sin veredicto)
si no se puede leer la población o está vacía.
Si el documento de salida contiene las marcas de la sección generada
`document-disposition` (comentarios `.. …`), solo reescribe lo que hay entre
ellas, con `generated_sections.py`. La salida es siempre un `.rst` (2, sin
veredicto, si no lo es: la salida en Markdown se retiró en la 1.4.0). No es
código de producción.
"""

import argparse
import csv
import os
import re
import subprocess
import sys
from collections import Counter
from collections.abc import Mapping
from pathlib import Path, PurePosixPath
from typing import Any

from tools.documentation.generated_sections import (
    GeneratedTable,
    UnsupportedOutputError,
    View,
    markers,
    render_view,
    replace_between_markers,
    require_rst,
)
from tools.documentation.layout import DOCUMENTATION_ROOT
from tools.documentation.source_documents import read_document

DISPOSITIONS = (
    "PRESERVE",
    "MOVE",
    "RENAME",
    "UPDATE",
    "SPLIT",
    "MERGE",
    "ARCHIVE",
    "EXCLUDE",
    "DEFER",
    "CONVERT",
    "REPLACE",
)
NEEDS_TARGET = {
    "MOVE",
    "RENAME",
    "UPDATE",
    "SPLIT",
    "MERGE",
    "ARCHIVE",
    "CONVERT",
    "REPLACE",
}
# Conversión de formato del documento (estrategia documental, §20): CONVERTED
# registra que la conversión a RST ya se hizo (origen y destino `.rst`); NONE
# conserva el sufijo. CONVERT (de Markdown a RST) se retiró en la 1.4.0: la
# raíz documental no tiene Markdown (ADR-0040).
CONVERSIONS = ("CONVERTED", "NONE")
REQUIRED = ("responsibility", "authority", "state", "justification", "tests")
FORMATS = {
    ".md": "Markdown",
    ".rst": "reStructuredText",
    ".json": "JSON",
    ".txt": "Texto",
    ".py": "Python",
    ".csv": "CSV",
}
LINK = re.compile(r"\]\(([^)\s]+)\)")
REFUSED = 2


def listed_files(repository: Path, *paths: str) -> list[str]:
    """Archivos versionados o nuevos sin ignorar bajo las rutas dadas."""
    result = subprocess.run(
        [
            *("git", "-C", str(repository), "ls-files"),
            *("--cached", "--others", "--exclude-standard", "--", *paths),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        raise OSError(result.stderr.strip() or "git ls-files failed")
    return sorted(set(result.stdout.split()))


def rst_targets(repository: Path, document: str) -> list[str]:
    """Destinos por ruta (`:doc:` y enlaces relativos) de un documento RST.

    Un `:doc:` absoluto se resuelve desde la raíz documental, que es la carpeta
    del documento raíz más cercano con `conf.py`; sin ella, desde el documento.
    """
    structure = read_document(repository / document)
    targets = []
    for reference in structure.references:
        if reference.kind == "path":
            targets.append(reference.target)
        elif reference.kind == "doc":
            stem = reference.target
            folder = (repository / document).parent
            if stem.startswith("/"):
                base = next(
                    (p for p in folder.parents if (p / "conf.py").is_file()), folder
                )
                stem = os.path.relpath(base / stem.lstrip("/"), folder)
            targets.append(f"{stem}.rst")
    return targets


def link_targets(repository: Path, document: str) -> set[str]:
    """Rutas del repositorio a las que enlaza un documento.

    Los RST de la raíz documental; los Markdown, solo de fuera de ella
    (README.md, third_party/).
    """
    if document.endswith(".rst"):
        raw_targets = rst_targets(repository, document)
    else:
        raw_targets = LINK.findall((repository / document).read_text("utf-8"))
    targets = set()
    for raw in raw_targets:
        if raw.startswith(("http:", "https:", "mailto:", "#")):
            continue
        relative = raw.split("#", 1)[0]
        if not relative:
            continue
        targets.add(normalized(PurePosixPath(document).parent / relative))
    return targets


def normalized(path: PurePosixPath) -> str:
    """Ruta sin `.` ni `..`, sin salir de la raíz del repositorio."""
    parts: list[str] = []
    for part in path.parts:
        if part == "..":
            if parts:
                parts.pop()
        elif part != ".":
            parts.append(part)
    return "/".join(parts)


def measured(
    repository: Path, root: str, population: list[str]
) -> dict[str, dict[str, Any]]:
    """Formato, referencias y dependencias de cada archivo de la población."""
    linking = [f"{root}/{p}" for p in population if p.endswith((".md", ".rst"))]
    linking += [
        p
        for p in listed_files(repository, "README.md", "third_party")
        if p.endswith(".md")
    ]
    outgoing = {doc: link_targets(repository, doc) - {doc} for doc in linking}
    others = [
        p
        for p in listed_files(repository, ".")
        if not p.startswith(f"{root}/")
        and (repository / p).is_file()
        and p.endswith((".py", ".toml", ".ps1", ".sh", ".md", ".gitignore"))
    ]
    texts = {p: (repository / p).read_text("utf-8", errors="replace") for p in others}
    result = {}
    for path in population:
        full = f"{root}/{path}"
        result[path] = {
            "format": FORMATS.get(PurePosixPath(path).suffix, "Otro"),
            "incoming": sum(full in targets for targets in outgoing.values()),
            "outgoing": len(outgoing.get(full, set())),
            "dependencies": sorted(p for p, text in texts.items() if full in text),
        }
    return result


def row_problems(population: list[str], rows: list[dict[str, str]]) -> list[str]:
    """Archivos sin fila, filas sin archivo, duplicados y filas inválidas."""
    listed = Counter(row["path"] for row in rows)
    problems = [f"missing row: {p}" for p in sorted(set(population) - set(listed))]
    problems += [f"not a document: {p}" for p in sorted(set(listed) - set(population))]
    problems += [f"listed {n} times: {p}" for p, n in sorted(listed.items()) if n > 1]
    for row in rows:
        if row["disposition"] not in DISPOSITIONS:
            problems.append(
                f"unknown disposition {row['disposition']!r}: {row['path']}"
            )
        if row["disposition"] in NEEDS_TARGET and not row["target"]:
            problems.append(f"{row['disposition']} without target: {row['path']}")
        problems += [
            f"empty {field}: {row['path']}" for field in REQUIRED if not row[field]
        ]
        problems += conversion_problems(row)
    return problems


def conversion_problems(row: Mapping[str, str | None]) -> list[str]:
    """La conversión declarada y el sufijo del destino concuerdan."""
    path = row["path"] or ""
    conversion = row.get("conversion")
    if conversion not in CONVERSIONS:
        return [f"unknown conversion {conversion!r}: {path}"]
    target = PurePosixPath(row["target"]) if row["target"] else None
    source = PurePosixPath(path).suffix
    if conversion == "CONVERTED":
        if source != ".rst" or target is None or target.suffix != ".rst":
            return [f"CONVERTED needs an .rst document and target: {path}"]
    elif target is not None and target.suffix and target.suffix != source:
        return [f"NONE keeps the suffix {source}: {path}"]
    return []


def render(rows: list[dict[str, str]], facts: dict[str, dict[str, Any]]) -> View:
    """Resumen por área y disposición, y tabla completa."""

    def area(path: str) -> str:
        return path.split("/", 1)[0] if "/" in path else "(raíz)"

    areas = sorted({area(r["path"]) for r in rows})
    counts = Counter((area(r["path"]), r["disposition"]) for r in rows)
    used = [d for d in DISPOSITIONS if any(r["disposition"] == d for r in rows)]
    summary_rows = [
        (
            name,
            str(sum(counts[(name, d)] for d in DISPOSITIONS)),
            *(str(counts[(name, d)]) for d in used),
        )
        for name in areas
    ]
    summary_rows.append(
        (
            "**Total**",
            f"**{len(rows)}**",
            *(str(sum(counts[(a, d)] for a in areas)) for d in used),
        )
    )
    summary = GeneratedTable(
        ("Área", "Total", *(f"`{d}`" for d in used)), tuple(summary_rows)
    )
    header = (
        "Ruta actual",
        "Responsabilidad",
        "Autoridad",
        "Formato",
        "Estado",
        "Dependencias",
        "Entrantes",
        "Salientes",
        "Disposición",
        "Destino candidato",
        "Conversión",
        "Justificación",
        "Riesgos",
        "Pruebas necesarias",
    )
    table_rows = []
    for row in sorted(rows, key=lambda r: r["path"]):
        fact = facts[row["path"]]
        dependencies = ", ".join(f"`{d}`" for d in fact["dependencies"]) or "—"
        target = f"`{row['target']}`" if row["target"] else "—"
        table_rows.append(
            (
                f"`{row['path']}`",
                row["responsibility"],
                row["authority"],
                fact["format"],
                row["state"],
                dependencies,
                str(fact["incoming"]),
                str(fact["outgoing"]),
                f"`{row['disposition']}`",
                target,
                f"`{row['conversion']}`",
                row["justification"],
                row["risks"] or "—",
                row["tests"],
            )
        )
    return View(
        (
            f"Archivos: **{len(rows)}**.",
            summary,
            GeneratedTable(header, tuple(table_rows)),
        )
    )


NAME = "document-disposition"


def updated_text(path: Path, view: View) -> str:
    """Texto del documento de salida con la vista actual entre sus marcas."""
    content = render_view(view)
    text = path.read_text("utf-8") if path.exists() else ""
    replaced = replace_between_markers(text, markers(NAME), content)
    return replaced if replaced is not None else content + "\n"


def write_output(path: Path, view: View) -> None:
    """Escribe la vista entre las marcas del documento RST, o el archivo completo."""
    path.write_text(updated_text(path, view), "utf-8")


def output_refusal(*outputs: Path | None) -> str | None:
    """Motivo para rehusar un documento de salida que no es RST, o None."""
    try:
        for output in outputs:
            if output:
                require_rst(output)
    except UnsupportedOutputError as error:
        return f"REFUSED: {error}"
    return None


def main() -> int:
    """Comprueba la correspondencia y escribe la matriz."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repository", type=Path, default=Path())
    parser.add_argument("--root", default=DOCUMENTATION_ROOT.as_posix())
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    parser.add_argument(
        "--check-output",
        type=Path,
        help="falla si la vista de este documento no es la que escribiría --output",
    )
    arguments = parser.parse_args()
    refusal = output_refusal(arguments.output, arguments.check_output)
    if refusal:
        print(refusal)
        return REFUSED
    root = arguments.root.rstrip("/")
    try:
        files = listed_files(arguments.repository, root)
    except OSError as error:
        print(f"REFUSED: cannot list the documentation ({error})")
        return REFUSED
    population = [p.removeprefix(f"{root}/") for p in files]
    if not population:
        print("REFUSED: empty population")
        return REFUSED
    with arguments.data.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    problems = row_problems(population, rows)
    for problem in problems:
        print(problem)
    print(
        f"population: {len(population)}; rows: {len(rows)}; problems: {len(problems)}"
    )
    if problems:
        return 1
    return write_and_check(arguments, rows, root, population)


def write_and_check(
    arguments: argparse.Namespace,
    rows: list[dict[str, str]],
    root: str,
    population: list[str],
) -> int:
    """Escribe la vista con --output y la compara con --check-output."""
    if not (arguments.output or arguments.check_output):
        return 0
    view = render(rows, measured(arguments.repository, root, population))
    if arguments.output:
        write_output(arguments.output, view)
    check = arguments.check_output
    if check and (
        not check.is_file() or check.read_text("utf-8") != updated_text(check, view)
    ):
        print(f"view out of date: {check} (regenerate with --output)")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
