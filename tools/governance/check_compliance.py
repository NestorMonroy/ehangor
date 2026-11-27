"""Verifica la matriz de cumplimiento de las instrucciones operativas.

Comprueba la consistencia estructural de
`project-management/compliance-matrix.md` (relativa a la raíz documental):

1. La tabla entre `<!-- compliance-obligations:start -->` y
   `<!-- compliance-obligations:end -->` tiene ocho columnas por fila; cada
   obligación tiene un identificador `I<instrucción>-<sección>[sufijo]` único,
   coherente con su procedencia (`I111-05` procede de «1.1.1, §5»), un tipo
   y un estado de su vocabulario, y un apartado solo puede ser
   `NOT_APPLICABLE`.
2. Evidencia: una obligación `SATISFIED`, `PARTIAL` o `NONCOMPLIANT` cita su
   evidencia (la celda no está vacía ni es «—»).
3. Población: las secciones de cada instrucción son consecutivas desde la 1;
   una sección que falta es una obligación ausente.
4. La vista por ámbitos entre `<!-- compliance-scopes:start -->` y
   `<!-- compliance-scopes:end -->` coincide con la derivada de las
   obligaciones: el estado de un ámbito es el más grave de sus obligaciones
   aplicables (NONCOMPLIANT, PENDING, NOT_VERIFIED, PARTIAL, DEFERRED,
   SATISFIED), o NOT_APPLICABLE si no tiene ninguna. Con --write, la vista se
   reescribe.

Es consistencia estructural, no corrección semántica: no descubre las
obligaciones de una instrucción ni juzga si la evidencia citada basta.

Uso, desde la raíz del repositorio:

    uv run python -m tools.governance.check_compliance            # verificar
    uv run python -m tools.governance.check_compliance --write    # regenerar
    uv run python -m tools.governance.check_compliance --root RUTA

Termina con 0 si la matriz es coherente y con 1 si no. Rehúsa con 2, sin
emitir veredicto, si falta la matriz o su tabla de obligaciones está vacía.
"""

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

from tools.documentation.generated_sections import (
    generated_section_problems,
    marked_rows,
    markers,
)
from tools.documentation.layout import DOCUMENTATION_ROOT

COMPLIANCE = Path("project-management/compliance-matrix.md")
OBLIGATION_TABLE = "compliance-obligations"
SCOPES_TABLE = "compliance-scopes"
COLUMNS = 8
OBLIGATION_ID = re.compile(r"^I(\d)(\d)(\d)-(\d{2,3})[a-z]?$")
PROVENANCE = re.compile(r"^(\d+)\.(\d+)\.(\d+), §(\d+)\b")
OBLIGATION_TYPES = (
    "Apartado",
    "Obligación",
    "Restricción",
    "Entregable",
    "Criterio",
    "Actividad",
)
SECTION_TYPE = "Apartado"
# Orden de precedencia: el estado consolidado de un ámbito es el primero de esta
# lista presente entre sus obligaciones aplicables. Un ámbito con una sola
# obligación pendiente o incumplida no puede figurar como satisfecho.
COMPLIANCE_STATES = (
    "NONCOMPLIANT",
    "PENDING",
    "NOT_VERIFIED",
    "PARTIAL",
    "DEFERRED",
    "SATISFIED",
)
NOT_APPLICABLE_STATE = "NOT_APPLICABLE"
# Estados que afirman algo comprobado y por tanto citan su evidencia.
EVIDENCED_STATES = ("SATISFIED", "PARTIAL", "NONCOMPLIANT")
NO_VALUE = ("", "—")
REFUSED = 2


def consolidated_state(states: list[str]) -> str:
    """Estado de un ámbito derivado de los estados de sus obligaciones."""
    applicable = [state for state in states if state != NOT_APPLICABLE_STATE]
    if not applicable:
        return NOT_APPLICABLE_STATE
    return min(applicable, key=COMPLIANCE_STATES.index)


def compliance_scopes(rows: list[list[str]]) -> str:
    """Vista por ámbitos calculada a partir de las obligaciones individuales."""
    scopes: dict[str, list[str]] = {}
    for row in rows:
        scopes.setdefault(row[4], []).append(row[5].strip("`"))
    lines = [
        "| Ámbito | Obligaciones | Aplicables | `SATISFIED` | `PARTIAL` "
        "| `NONCOMPLIANT` | Otras | Estado consolidado |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for scope, states in scopes.items():
        counts = Counter(states)
        applicable = len(states) - counts[NOT_APPLICABLE_STATE]
        others = applicable - counts["SATISFIED"] - counts["PARTIAL"]
        others -= counts["NONCOMPLIANT"]
        lines.append(
            f"| {scope} | {len(states)} | {applicable} | {counts['SATISFIED']} "
            f"| {counts['PARTIAL']} | {counts['NONCOMPLIANT']} | {others} "
            f"| `{consolidated_state(states)}` |"
        )
    return "\n".join(lines)


def provenance_problem(name: str, row: list[str]) -> str | None:
    """Incoherencia entre el identificador y la procedencia de una obligación."""
    identifier = OBLIGATION_ID.match(row[0])
    provenance = PROVENANCE.match(row[1])
    if identifier is None:
        return None
    if provenance is None:
        return f"{name}: {row[0]} has no provenance «X.Y.Z, §N»: {row[1]!r}"
    if identifier.groups()[:3] != provenance.groups()[:3] or int(
        identifier.group(4)
    ) != int(provenance.group(4)):
        return f"{name}: {row[0]} does not match its provenance {row[1]!r}"
    return None


def row_problems(name: str, row: list[str]) -> list[str]:
    """Identificador, procedencia, tipo, estado y evidencia de una fila válida."""
    problems: list[str] = []
    state = row[5].strip("`")
    if not OBLIGATION_ID.match(row[0]):
        problems.append(f"{name}: invalid obligation id {row[0]!r}")
    mismatch = provenance_problem(name, row)
    if mismatch:
        problems.append(mismatch)
    if row[2] not in OBLIGATION_TYPES:
        problems.append(f"{name}: {row[0]} has unknown type {row[2]!r}")
    if state not in {*COMPLIANCE_STATES, NOT_APPLICABLE_STATE}:
        problems.append(f"{name}: {row[0]} has unknown state {row[5]!r}")
    if row[2] == SECTION_TYPE and state != NOT_APPLICABLE_STATE:
        problems.append(
            f"{name}: {row[0]} is a {SECTION_TYPE} and must be {NOT_APPLICABLE_STATE}"
        )
    if state in EVIDENCED_STATES and row[6] in NO_VALUE:
        problems.append(f"{name}: {row[0]} is {state} without evidence")
    return problems


def missing_sections(rows: list[list[str]], covered: tuple[str, ...] = ()) -> list[str]:
    """Secciones ausentes entre la 1 y la última de cada instrucción.

    Una sección sin fila propia no falta si figura en la tabla de
    correspondencia (apartados sin obligación propia o reiterados).
    """
    sections: dict[str, set[int]] = {}
    for identifier in [row[0] for row in rows] + list(covered):
        match = OBLIGATION_ID.match(identifier)
        if match:
            instruction = "I" + "".join(match.groups()[:3])
            sections.setdefault(instruction, set()).add(int(match.group(4)))
    return [
        f"{instruction}-{number:02d}"
        for instruction, found in sorted(sections.items())
        for number in range(1, max(found) + 1)
        if number not in found
    ]


def obligation_row_problems(
    name: str, rows: list[list[str]], covered: tuple[str, ...] = ()
) -> list[str]:
    """Filas inválidas, identificadores repetidos y secciones ausentes."""
    problems: list[str] = []
    for row in rows:
        if len(row) != COLUMNS:
            problems.append(f"{name}: {row[0]} has {len(row)} columns")
            continue
        problems += row_problems(name, row)
    problems.extend(
        f"{name}: {identifier} is listed {count} times"
        for identifier, count in sorted(Counter(row[0] for row in rows).items())
        if count > 1
    )
    problems.extend(
        f"{name}: {identifier} is missing (sections must be consecutive)"
        for identifier in missing_sections(rows, covered)
    )
    return problems


CORRESPONDENCE_HEADER = "| Apartado | Procedencia | Título | Tratamiento |"


def correspondence(path: Path) -> tuple[str, ...]:
    """Apartados de la tabla de correspondencia, sin fila propia en el §4."""
    if not path.is_file():
        return ()
    identifiers: list[str] = []
    inside = False
    for line in path.read_text("utf-8").splitlines():
        if line.startswith(CORRESPONDENCE_HEADER):
            inside = True
            continue
        if inside and not line.startswith("|"):
            break
        if inside:
            cell = line.split("|")[1].strip()
            if OBLIGATION_ID.match(cell):
                identifiers.append(cell)
    return tuple(identifiers)


def compliance_rows(root: Path, documentation: Path) -> list[list[str]] | None:
    """Filas de obligaciones, o None si falta la matriz."""
    path = root / documentation / COMPLIANCE
    if not path.is_file():
        return None
    return marked_rows(path.read_text("utf-8"), OBLIGATION_TABLE)


def compliance_problems(
    root: Path, documentation: Path, rows: list[list[str]] | None, *, write: bool
) -> list[str]:
    """Obligaciones válidas y vista por ámbitos coincidente con ellas."""
    relative = documentation / COMPLIANCE
    name = relative.as_posix()
    if rows is None:
        return [f"{name}: missing {OBLIGATION_TABLE} markers"]
    problems = obligation_row_problems(name, rows, correspondence(root / relative))
    if problems:
        return problems
    return generated_section_problems(
        root, relative, markers(SCOPES_TABLE), compliance_scopes(rows), write=write
    )


def main(arguments: list[str] | None = None) -> int:
    """Verifica la matriz: 0 coherente, 1 incoherente, 2 sin veredicto."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument(
        "--documentation-root",
        type=Path,
        default=DOCUMENTATION_ROOT,
        help=f"relative to --root (default: {DOCUMENTATION_ROOT.as_posix()})",
    )
    parser.add_argument(
        "--write", action="store_true", help="regenerate the scope view"
    )
    options = parser.parse_args(arguments)
    root = options.root.resolve()
    name = (options.documentation_root / COMPLIANCE).as_posix()
    if not (root / options.documentation_root / COMPLIANCE).is_file():
        print(f"{name}: canonical input missing")
        print("compliance matrix: REFUSED (no verdict emitted)")
        return REFUSED
    rows = compliance_rows(root, options.documentation_root)
    if rows is not None and not rows:
        print(f"{name}: {OBLIGATION_TABLE} has no obligation (empty population)")
        print("compliance matrix: REFUSED (no verdict emitted)")
        return REFUSED
    problems = compliance_problems(
        root, options.documentation_root, rows, write=options.write
    )
    for problem in problems:
        print(problem)
    population = len(rows or [])
    applicable = sum(
        1 for row in rows or [] if row[5:6] != [f"`{NOT_APPLICABLE_STATE}`"]
    )
    print(f"obligations: {population}; applicable: {applicable}")
    print(
        "compliance matrix: " + ("OK" if not problems else f"{len(problems)} problems")
    )
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
