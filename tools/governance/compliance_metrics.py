"""Métricas de cumplimiento derivadas de la matriz (instrucción 1.2.1, §140).

Tres tablas que no mezclan unidades ni dimensiones: obligaciones por
instrucción y estado (veredicto), obligaciones por vigencia y estado (la
vigencia sale de los cambios autorizados, no del estado) y criterios de
aceptación por estado (explícitos e implícitos, con denominadores propios).
Se publican entre `<!-- compliance-metrics:start -->` y
`<!-- compliance-metrics:end -->` y no se editan a mano.
"""

from collections import Counter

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


def header(first: str, unit: str) -> list[str]:
    """Encabezado de una tabla por estados."""
    states = " | ".join(f"`{state}`" for state in STATE_ORDER)
    return [
        f"| {first} | {unit} | {states} |",
        "|---|" + "---|" * (len(STATE_ORDER) + 1),
    ]


def line(label: str, states: list[str]) -> str:
    """Fila con el total y el recuento de cada estado."""
    counts = Counter(states)
    cells = " | ".join(str(counts[state]) for state in STATE_ORDER)
    return f"| {label} | {len(states)} | {cells} |"


def by_instruction(obligations: list[list[str]]) -> list[str]:
    """Obligaciones por instrucción de procedencia y estado."""
    groups: dict[tuple[int, int, int], list[str]] = {}
    for row in obligations:
        instruction = instruction_of(row[0])
        if instruction is not None:
            groups.setdefault(instruction, []).append(state_of(row[5]))
    lines = header("Instrucción", "Obligaciones")
    for instruction in sorted(groups):
        label = ".".join(str(part) for part in instruction)
        lines.append(line(label, groups[instruction]))
    lines.append(line("Total", [state_of(row[5]) for row in obligations]))
    return lines


def by_validity(
    obligations: list[list[str]], changes: list[AuthorizedChange]
) -> list[str]:
    """Obligaciones por vigencia derivada y estado."""
    groups: dict[str, list[str]] = {name: [] for name in VALIDITY_ORDER}
    for row in obligations:
        groups[validity(row[0], changes)].append(state_of(row[5]))
    lines = header("Vigencia", "Obligaciones")
    lines.extend(line(name, groups[name]) for name in VALIDITY_ORDER)
    return lines


def by_criterion(obligations: list[list[str]], criteria: list[list[str]]) -> list[str]:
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
    lines = header("Criterios de aceptación", "Criterios")
    lines.append(line(f"Explícitos ({with_criteria} obligaciones)", explicit))
    lines.append(
        line(f"Implícitos, uno por obligación ({len(implicit)} obligaciones)", implicit)
    )
    lines.append(line("Total", explicit + implicit))
    return lines


def compliance_metrics(
    obligations: list[list[str]],
    changes: list[AuthorizedChange],
    criteria: list[list[str]],
) -> str:
    """Las tres tablas de métricas, separadas por una línea en blanco."""
    tables = (
        by_instruction(obligations),
        by_validity(obligations, changes),
        by_criterion(obligations, criteria),
    )
    return "\n\n".join("\n".join(table) for table in tables)
