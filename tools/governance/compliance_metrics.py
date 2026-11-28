"""Métricas de cumplimiento derivadas de la matriz (instrucción 1.2.1, §140).

Tres tablas que no mezclan unidades ni dimensiones: obligaciones por
instrucción y estado (veredicto), obligaciones por vigencia y estado (la
vigencia sale de los cambios autorizados, no del estado) y criterios de
aceptación por estado (explícitos e implícitos, con denominadores propios).
Se publican entre las marcas `compliance-metrics` del documento, en su
formato (Markdown o RST), y no se editan a mano.
"""

from collections import Counter

from tools.documentation.generated_sections import GeneratedTable, View
from tools.governance.compliance_changes import (
    VALIDITY_ORDER,
    AuthorizedChange,
    validity,
)
from tools.governance.compliance_criteria import criteria_by_obligation
from tools.governance.compliance_vocabulary import instruction_of, state_of

METRICS_TABLE = "compliance-metrics"
STATE_ORDER = (
    "SATISFIED",
    "PARTIAL",
    "PENDING",
    "DEFERRED",
    "NOT_VERIFIED",
    "NONCOMPLIANT",
    "NOT_APPLICABLE",
)


def header(first: str, unit: str) -> tuple[str, ...]:
    """Encabezado de una tabla por estados."""
    return (first, unit, *(f"`{state}`" for state in STATE_ORDER))


def line(label: str, states: list[str]) -> tuple[str, ...]:
    """Fila con el total y el recuento de cada estado."""
    counts = Counter(states)
    return (label, str(len(states)), *(str(counts[state]) for state in STATE_ORDER))


def by_instruction(obligations: list[list[str]]) -> GeneratedTable:
    """Obligaciones por instrucción de procedencia y estado."""
    groups: dict[tuple[int, int, int], list[str]] = {}
    for row in obligations:
        instruction = instruction_of(row[0])
        if instruction is not None:
            groups.setdefault(instruction, []).append(state_of(row[5]))
    lines = [
        line(".".join(str(part) for part in instruction), groups[instruction])
        for instruction in sorted(groups)
    ]
    lines.append(line("Total", [state_of(row[5]) for row in obligations]))
    return GeneratedTable(header("Instrucción", "Obligaciones"), tuple(lines))


def by_validity(
    obligations: list[list[str]], changes: list[AuthorizedChange]
) -> GeneratedTable:
    """Obligaciones por vigencia derivada y estado."""
    groups: dict[str, list[str]] = {name: [] for name in VALIDITY_ORDER}
    for row in obligations:
        groups[validity(row[0], changes)].append(state_of(row[5]))
    lines = tuple(line(name, groups[name]) for name in VALIDITY_ORDER)
    return GeneratedTable(header("Vigencia", "Obligaciones"), lines)


def by_criterion(
    obligations: list[list[str]], criteria: list[list[str]]
) -> GeneratedTable:
    """Criterios explícitos e implícitos por estado."""
    grouped = criteria_by_obligation(criteria)
    known = {row[0] for row in obligations}
    explicit = [
        state_of(row[2])
        for obligation, rows in grouped.items()
        if obligation in known
        for row in rows
    ]
    implicit = [state_of(row[5]) for row in obligations if row[0] not in grouped]
    with_criteria = len(known & set(grouped))
    lines = (
        line(f"Explícitos ({with_criteria} obligaciones)", explicit),
        line(
            f"Implícitos, uno por obligación ({len(implicit)} obligaciones)", implicit
        ),
        line("Total", explicit + implicit),
    )
    return GeneratedTable(header("Criterios de aceptación", "Criterios"), lines)


def compliance_metrics(
    obligations: list[list[str]],
    changes: list[AuthorizedChange],
    criteria: list[list[str]],
) -> View:
    """Las tres tablas de métricas, en el formato del documento de destino."""
    return View(
        (
            by_instruction(obligations),
            by_validity(obligations, changes),
            by_criterion(obligations, criteria),
        )
    )
