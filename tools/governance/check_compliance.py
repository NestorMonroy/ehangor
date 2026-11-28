"""Verifica la matriz de cumplimiento de las instrucciones operativas.

Comprueba la consistencia estructural de la matriz
`project-management/compliance-matrix` (relativa a la raíz documental), en
Markdown (`.md`) o en reStructuredText (`.rst`): el documento se resuelve y se
lee con los lectores comunes (`source_documents`), que entregan la misma
estructura en los dos formatos; las tablas se leen como texto sin marcas.

1. Obligaciones (`compliance-obligations`): ocho columnas por fila; un
   identificador `I<instrucción>-<sección>[sufijo]` único y coherente con su
   procedencia (`I111-05` procede de «1.1.1, §5»); un tipo y un estado de su
   vocabulario; un apartado solo puede ser `NOT_APPLICABLE`.
2. Evidencia y clasificación: una obligación `SATISFIED`, `PARTIAL` o
   `NONCOMPLIANT` cita su evidencia; una `NOT_VERIFIED` empieza su
   «Pendiente» con una causa del §92 de la 1.2.1; una `PARTIAL`, `PENDING` o
   `DEFERRED`, con una clase del §95 (`DEFERRED`, «Diferida
   deliberadamente»); una `NONCOMPLIANT` declara su «Acción correctiva:».
3. Población: las secciones de cada instrucción, con fila o en la tabla de
   correspondencia, son consecutivas desde la 1 y llegan al número de
   apartados declarado en `compliance-population`; una instrucción con
   obligaciones y sin población declarada es un error.
4. Correspondencia: cada apartado sin fila propia tiene un tratamiento del
   vocabulario y remite solo a obligaciones o apartados que existen.
5. Cambios autorizados (`compliance-changes`, `compliance_changes`) y
   criterios de aceptación (`compliance-criteria`, `compliance_criteria`):
   referencias existentes en los dos sentidos, vigencia bien formada,
   veredictos que no confunden vigencia con cumplimiento y obligaciones con
   el estado consolidado de sus criterios.
6. Incumplimientos (`compliance-noncompliance`, `compliance_noncompliance`,
   instrucción 1.3.0, §106): cada obligación `NONCOMPLIANT` tiene su registro,
   con un estado de resolución («Abierto» o «Resuelto») que no es un veredicto
   y un estado resultante igual al de la obligación.
7. Vistas generadas: la vista por ámbitos (`compliance-scopes`; el estado de
   un ámbito es el más grave de sus obligaciones aplicables, en el orden
   NONCOMPLIANT, PENDING, NOT_VERIFIED, PARTIAL, DEFERRED, SATISFIED, o
   NOT_APPLICABLE si no tiene ninguna) y las métricas (`compliance-metrics`)
   coinciden con las derivadas. Con --write, se reescriben.

Es consistencia estructural y no sustituye la auditoría semántica: no descubre
las obligaciones de una instrucción, no juzga si una fila es una obligación
individual ni si la evidencia citada basta, ni si un cambio autorizado existe
realmente fuera de la matriz.

Uso, desde la raíz del repositorio:

    uv run python -m tools.governance.check_compliance            # verificar
    uv run python -m tools.governance.check_compliance --write    # regenerar
    uv run python -m tools.governance.check_compliance --root RUTA

Termina con 0 si la matriz es coherente y con 1 si no. Rehúsa con 2, sin
emitir veredicto, si falta la matriz, está en los dos formatos o en uno no
reconocido, no se puede interpretar (incluida una tabla no uniforme) o su
tabla de obligaciones está vacía.
"""

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

from tools.documentation.document_structure import (
    DocumentStructure,
    InterpretationError,
)
from tools.documentation.generated_sections import (
    GeneratedTable,
    View,
    view_problems,
)
from tools.documentation.layout import DOCUMENTATION_ROOT
from tools.documentation.source_documents import (
    UnresolvedSourceError,
    read_document,
    resolve,
)
from tools.governance.compliance_changes import (
    CHANGES_TABLE,
    authorized_changes,
    changes_problems,
)
from tools.governance.compliance_criteria import CRITERIA_TABLE, criteria_problems
from tools.governance.compliance_metrics import METRICS_TABLE, compliance_metrics
from tools.governance.compliance_noncompliance import (
    NONCOMPLIANCE_TABLE,
    noncompliance_problems,
)
from tools.governance.compliance_vocabulary import (
    ALL_STATES,
    COMPLIANCE_STATES,
    EVIDENCED_STATES,
    NO_VALUE,
    NOT_APPLICABLE_STATE,
    OBLIGATION_ID,
    OBLIGATION_TOKEN,
    pending_class_problem,
    state_of,
    version,
)

COMPLIANCE = Path("project-management/compliance-matrix")
OBLIGATION_TABLE = "compliance-obligations"
SCOPES_TABLE = "compliance-scopes"
POPULATION_TABLE = "compliance-population"
COLUMNS = 8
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
CORRESPONDENCE_HEADER = ("Apartado", "Procedencia", "Título", "Tratamiento")
CORRESPONDENCE_COLUMNS = 5
CORRESPONDENCE_TREATMENTS = (
    "Sin obligación propia: contexto",
    "Sin obligación propia: criterio que reitera obligaciones",
    "Reiterada",
    "Reiterada con cambio de alcance",
    "Reiterada en parte",
)
REFUSED = 2
__all__ = ["COMPLIANCE_STATES", "consolidated_state", "main"]


def consolidated_state(states: list[str]) -> str:
    """Estado de un ámbito derivado de los estados de sus obligaciones."""
    applicable = [state for state in states if state != NOT_APPLICABLE_STATE]
    if not applicable:
        return NOT_APPLICABLE_STATE
    return min(applicable, key=COMPLIANCE_STATES.index)


SCOPES_HEADER = (
    "Ámbito",
    "Obligaciones",
    "Aplicables",
    "`SATISFIED`",
    "`PARTIAL`",
    "`NONCOMPLIANT`",
    "Otras",
    "Estado consolidado",
)


def compliance_scopes(rows: list[list[str]]) -> View:
    """Vista por ámbitos calculada a partir de las obligaciones individuales."""
    scopes: dict[str, list[str]] = {}
    for row in rows:
        scopes.setdefault(row[4], []).append(state_of(row[5]))
    lines: list[tuple[str, ...]] = []
    for scope, states in scopes.items():
        counts = Counter(states)
        applicable = len(states) - counts[NOT_APPLICABLE_STATE]
        others = applicable - counts["SATISFIED"] - counts["PARTIAL"]
        others -= counts["NONCOMPLIANT"]
        lines.append(
            (
                scope,
                str(len(states)),
                str(applicable),
                str(counts["SATISFIED"]),
                str(counts["PARTIAL"]),
                str(counts["NONCOMPLIANT"]),
                str(others),
                f"`{consolidated_state(states)}`",
            )
        )
    return View((GeneratedTable(SCOPES_HEADER, tuple(lines)),))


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
    """Identificador, procedencia, tipo, estado, evidencia y clasificación."""
    problems: list[str] = []
    state = state_of(row[5])
    if not OBLIGATION_ID.match(row[0]):
        problems.append(f"{name}: invalid obligation id {row[0]!r}")
    mismatch = provenance_problem(name, row)
    if mismatch:
        problems.append(mismatch)
    if row[2] not in OBLIGATION_TYPES:
        problems.append(f"{name}: {row[0]} has unknown type {row[2]!r}")
    if state not in ALL_STATES:
        problems.append(f"{name}: {row[0]} has unknown state {row[5]!r}")
    if row[2] == SECTION_TYPE and state != NOT_APPLICABLE_STATE:
        problems.append(
            f"{name}: {row[0]} is a {SECTION_TYPE} and must be {NOT_APPLICABLE_STATE}"
        )
    if state in EVIDENCED_STATES and row[6] in NO_VALUE:
        problems.append(f"{name}: {row[0]} is {state} without evidence")
    classification = pending_class_problem(f"{name}: {row[0]}", state, row[7])
    if classification:
        problems.append(classification)
    return problems


def sections_by_instruction(identifiers: list[str]) -> dict[str, set[int]]:
    """Secciones citadas por cada instrucción (`1.2.0` → {1, 2, …})."""
    sections: dict[str, set[int]] = {}
    for identifier in identifiers:
        match = OBLIGATION_ID.match(identifier)
        if match:
            instruction = ".".join(match.groups()[:3])
            sections.setdefault(instruction, set()).add(int(match.group(4)))
    return sections


def missing_sections(rows: list[list[str]], covered: tuple[str, ...] = ()) -> list[str]:
    """Secciones ausentes entre la 1 y la última de cada instrucción.

    Una sección sin fila propia no falta si figura en la tabla de
    correspondencia (apartados sin obligación propia o reiterados).
    """
    sections = sections_by_instruction([row[0] for row in rows] + list(covered))
    return [
        f"I{instruction.replace('.', '')}-{number:02d}"
        for instruction, found in sorted(sections.items())
        for number in range(1, max(found) + 1)
        if number not in found
    ]


def declared_population(
    name: str, declared: list[list[str]]
) -> tuple[dict[str, int], list[str]]:
    """Apartados declarados por instrucción y filas de población inválidas."""
    expected: dict[str, int] = {}
    problems: list[str] = []
    for row in declared:
        if len(row) < 2 or version(row[0]) is None or not row[1].isdigit():
            problems.append(f"{name}: invalid population row {row!r}")
        else:
            expected[row[0]] = int(row[1])
    return expected, problems


def population_problems(
    name: str,
    declared: list[list[str]],
    rows: list[list[str]],
    covered: tuple[str, ...],
) -> list[str]:
    """Instrucciones sin población declarada y apartados finales ausentes."""
    sections = sections_by_instruction([row[0] for row in rows] + list(covered))
    expected, problems = declared_population(name, declared)
    for instruction in sorted(set(sections) | set(expected)):
        found = sections.get(instruction, set())
        if instruction not in expected:
            problems.append(
                f"{name}: instruction {instruction} has no declared population"
            )
        elif not found:
            problems.append(f"{name}: instruction {instruction} has no obligation")
        elif max(found) != expected[instruction]:
            problems.append(
                f"{name}: instruction {instruction} covers {max(found)} sections, "
                f"{expected[instruction]} declared (incomplete population)"
            )
    return problems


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


def correspondence_rows(document: DocumentStructure) -> list[list[str]]:
    """Filas de la tabla de correspondencia (apartados sin fila propia)."""
    rows: list[list[str]] = []
    for table in document.tables:
        header = tuple(cell.plain for cell in table.header[-1]) if table.header else ()
        if header[:4] != CORRESPONDENCE_HEADER:
            continue
        rows += [cells for cells in table.cells() if OBLIGATION_ID.match(cells[0])]
    return rows


def correspondence_problems(
    name: str, entries: list[list[str]], rows: list[list[str]]
) -> list[str]:
    """Tratamientos del vocabulario y remisiones a identificadores existentes."""
    known = {row[0] for row in rows} | {entry[0] for entry in entries}
    problems: list[str] = []
    for entry in entries:
        if len(entry) != CORRESPONDENCE_COLUMNS:
            problems.append(
                f"{name}: correspondence {entry[0]} has {len(entry)} columns"
            )
            continue
        if entry[3] not in CORRESPONDENCE_TREATMENTS:
            problems.append(
                f"{name}: correspondence {entry[0]} has unknown treatment {entry[3]!r}"
            )
        problems.extend(
            f"{name}: correspondence {entry[0]} refers to missing {target}"
            for target in OBLIGATION_TOKEN.findall(entry[4])
            if target not in known
        )
    return problems


def region(document: DocumentStructure, name: str) -> list[list[str]] | None:
    """Celdas de las tablas entre las marcas `name`, o None si no hay marcas.

    Una tabla consumida que no es uniforme es un error de interpretación.
    """
    tables = document.regions.get(name)
    if tables is None:
        return None
    rows: list[list[str]] = []
    for table in tables:
        if table.malformed:
            raise InterpretationError(
                f"{document.path}:{table.line}: table {name} rows do not have the"
                " same number of cells as its header"
            )
        rows += table.cells()
    return rows


def table(document: DocumentStructure, name: str) -> list[list[str]]:
    """Filas de una tabla opcional entre marcas (vacía si no existe)."""
    return region(document, name) or []


def structural_problems(
    document: DocumentStructure, name: str, rows: list[list[str]]
) -> list[str]:
    """Todas las comprobaciones que no reescriben vistas generadas."""
    entries = correspondence_rows(document)
    covered = tuple(entry[0] for entry in entries)
    declared = region(document, POPULATION_TABLE)
    problems = obligation_row_problems(name, rows, covered)
    if declared is None:
        problems.append(f"{name}: missing {POPULATION_TABLE} markers")
    else:
        problems += population_problems(name, declared, rows, covered)
    problems += correspondence_problems(name, entries, rows)
    valid = [row for row in rows if len(row) == COLUMNS]
    problems += changes_problems(name, table(document, CHANGES_TABLE), valid)
    problems += criteria_problems(name, table(document, CRITERIA_TABLE), valid)
    problems += noncompliance_problems(
        name, table(document, NONCOMPLIANCE_TABLE), valid
    )
    return problems


def compliance_problems(
    root: Path, relative: Path, document: DocumentStructure, *, write: bool
) -> list[str]:
    """Matriz coherente y vistas generadas coincidentes con ella."""
    name = relative.as_posix()
    rows = region(document, OBLIGATION_TABLE)
    if rows is None:
        return [f"{name}: missing {OBLIGATION_TABLE} markers"]
    problems = structural_problems(document, name, rows)
    if problems:
        return problems
    metrics = compliance_metrics(
        rows,
        authorized_changes(table(document, CHANGES_TABLE)),
        table(document, CRITERIA_TABLE),
    )
    return view_problems(
        root, relative, SCOPES_TABLE, compliance_scopes(rows), write=write
    ) + view_problems(root, relative, METRICS_TABLE, metrics, write=write)


def refuse(*messages: str) -> int:
    """Informa por qué no hay veredicto y devuelve el código de rechazo."""
    for message in messages:
        print(message)
    print("compliance matrix: REFUSED (no verdict emitted)")
    return REFUSED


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
        "--write", action="store_true", help="regenerate the generated views"
    )
    options = parser.parse_args(arguments)
    root = options.root.resolve()
    base = root / options.documentation_root
    name = (options.documentation_root / COMPLIANCE).as_posix()
    try:
        path = resolve(base, COMPLIANCE)
        if path is None:
            return refuse(f"{name}: canonical input missing")
        document = read_document(path)
        relative = path.relative_to(root)
        rows = region(document, OBLIGATION_TABLE)
        if rows is not None and not rows:
            return refuse(
                f"{relative.as_posix()}: {OBLIGATION_TABLE} has no obligation"
                " (empty population)"
            )
        problems = compliance_problems(root, relative, document, write=options.write)
    except (UnresolvedSourceError, InterpretationError) as error:
        return refuse(str(error))
    for problem in problems:
        print(problem)
    population = len(rows or [])
    applicable = sum(
        1 for row in rows or [] if state_of(row[5]) != NOT_APPLICABLE_STATE
    )
    print(f"obligations: {population}; applicable: {applicable}")
    print(
        "compliance matrix: " + ("OK" if not problems else f"{len(problems)} problems")
    )
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
