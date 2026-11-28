"""Criterios de aceptación de las obligaciones y su estado consolidado.

Instrucción 1.2.1, §89 y §90: `Instrucción → Apartado → Obligación → Criterio
→ Evidencia → Veredicto`. Una obligación puede descomponerse en criterios con
estado propio en la tabla entre `<!-- compliance-criteria:start -->` y
`<!-- compliance-criteria:end -->` (identificador `<obligación>.<n>`, numerado
desde 1). Entonces el estado de la obligación no se declara libremente: debe
ser el consolidado de sus criterios, y así ningún criterio pendiente queda
oculto en un registro agregado. Una obligación sin criterios explícitos tiene
un único criterio implícito: su propio enunciado.
"""

import re

from tools.governance.compliance_vocabulary import (
    ALL_STATES,
    COMPLIANCE_STATES,
    EVIDENCED_STATES,
    NO_VALUE,
    NOT_APPLICABLE_STATE,
    pending_class_problem,
    state_of,
)

CRITERIA_TABLE = "compliance-criteria"
CRITERION_COLUMNS = 5
CRITERION_ID = re.compile(r"^(I\d{3}-\d{2,3}[a-z]?)\.(\d+)$")
PROGRESSED = ("SATISFIED", "PARTIAL")
MISSING = ("PARTIAL", "PENDING", "NOT_VERIFIED")


def obligation_state(states: list[str]) -> str:
    """Estado de una obligación derivado de los de sus criterios.

    Un incumplimiento domina; criterios iguales dan su estado; una mezcla de
    algo satisfecho con algo que falta (parcial, pendiente o no verificado) es
    `PARTIAL`, «satisfecha en parte»; cualquier otra mezcla toma el más grave
    con la precedencia de los ámbitos (por ejemplo, satisfecho y diferido da
    `DEFERRED`).
    """
    applicable = [state for state in states if state != NOT_APPLICABLE_STATE]
    if not applicable:
        return NOT_APPLICABLE_STATE
    if "NONCOMPLIANT" in applicable:
        return "NONCOMPLIANT"
    if len(set(applicable)) == 1:
        return applicable[0]
    progressed = any(state in PROGRESSED for state in applicable)
    missing = any(state in MISSING for state in applicable)
    if progressed and missing:
        return "PARTIAL"
    return min(applicable, key=COMPLIANCE_STATES.index)


def criterion_row_problems(name: str, row: list[str], known: set[str]) -> list[str]:
    """Identificador, obligación, estado, evidencia y clasificación de un criterio."""
    if len(row) != CRITERION_COLUMNS:
        return [f"{name}: criterion {row[0]} has {len(row)} columns"]
    match = CRITERION_ID.match(row[0])
    if match is None:
        return [f"{name}: invalid criterion id {row[0]!r}"]
    problems: list[str] = []
    if match.group(1) not in known:
        problems.append(f"{name}: {row[0]} belongs to no obligation")
    state = state_of(row[2])
    if state not in ALL_STATES:
        problems.append(f"{name}: {row[0]} has unknown state {row[2]!r}")
    if state in EVIDENCED_STATES and row[3] in NO_VALUE:
        problems.append(f"{name}: {row[0]} is {state} without evidence")
    classification = pending_class_problem(f"{name}: {row[0]}", state, row[4])
    if classification:
        problems.append(classification)
    return problems


def criteria_by_obligation(rows: list[list[str]]) -> dict[str, list[list[str]]]:
    """Criterios bien identificados, agrupados por su obligación."""
    grouped: dict[str, list[list[str]]] = {}
    for row in rows:
        match = CRITERION_ID.match(row[0])
        if match and len(row) == CRITERION_COLUMNS:
            grouped.setdefault(match.group(1), []).append(row)
    return grouped


def numbering_problems(name: str, grouped: dict[str, list[list[str]]]) -> list[str]:
    """Criterios repetidos o con huecos en su numeración."""
    problems: list[str] = []
    for obligation, rows in grouped.items():
        numbers = [int(row[0].rsplit(".", 1)[1]) for row in rows]
        if len(numbers) != len(set(numbers)):
            problems.append(f"{name}: {obligation} lists a criterion twice")
        elif sorted(numbers) != list(range(1, len(numbers) + 1)):
            problems.append(f"{name}: criteria of {obligation} are not numbered 1..n")
    return problems


def criteria_problems(
    name: str, rows: list[list[str]], obligations: list[list[str]]
) -> list[str]:
    """Criterios válidos y obligaciones con el estado consolidado de sus criterios."""
    known = {row[0] for row in obligations}
    problems: list[str] = []
    for row in rows:
        problems += criterion_row_problems(name, row, known)
    grouped = criteria_by_obligation(rows)
    problems += numbering_problems(name, grouped)
    for row in obligations:
        criteria = grouped.get(row[0])
        if not criteria:
            continue
        expected = obligation_state([state_of(criterion[2]) for criterion in criteria])
        if state_of(row[5]) != expected:
            problems.append(
                f"{name}: {row[0]} is {state_of(row[5])} but its criteria "
                f"consolidate to {expected}"
            )
    return problems
