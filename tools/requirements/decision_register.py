"""Registro de decisiones: completo, sin repeticiones y con estados conocidos.

Comprueba la tabla entre las marcas `decision-register` de
`project-management/governance` (Markdown o RST): una fila por cada decisión
`D-N` definida en el análisis de requisitos, y solo esas, sin repetir, con un
estado de `DECISION_STATES`.

Es una responsabilidad de gobierno separada del verificador del modelo de
requisitos (inventario de mecanismos, §6): cambia con el registro, no con las
especificaciones. Lo ejecuta `check_requirements_model.py` en el gate
`requirements` porque necesita las decisiones definidas que interpreta la
biblioteca del modelo (`requirements_sources.py`).
"""

from collections import Counter

from tools.requirements.requirements_sources import (
    GOVERNANCE,
    Sources,
    defined_identifiers,
    region_rows,
)

DECISION_TABLE = "decision-register"
DECISION_STATES = ("Aprobada", "Pendiente", "Sustituida")
PENDING = "Pendiente"


def register_rows(sources: Sources) -> list[list[str]] | None:
    """Filas del registro, o None si falta el documento o sus marcas."""
    document = sources.document(GOVERNANCE)
    return region_rows(document, DECISION_TABLE) if document is not None else None


def pending_decisions(sources: Sources) -> set[str]:
    """Decisiones con estado pendiente en el registro."""
    return {row[0] for row in register_rows(sources) or [] if row[-1] == PENDING}


def decision_problems(sources: Sources) -> list[str]:
    """Registro de decisiones completo, sin repeticiones y con estados conocidos."""
    document = sources.document(GOVERNANCE)
    name = sources.display(GOVERNANCE)
    if document is None:
        return [f"{name}: missing"]
    rows = region_rows(document, DECISION_TABLE)
    if rows is None:
        return [f"{name}: missing {DECISION_TABLE} markers"]
    found = Counter(row[0] for row in rows)
    defined = {f"D-{value}" for value in defined_identifiers(sources)["D"]}
    return [
        *(f"{name}: {d} is not registered" for d in sorted(defined - set(found))),
        *(
            f"{name}: {d} is not a defined decision"
            for d in sorted(set(found) - defined)
        ),
        *(
            f"{name}: {d} is registered twice"
            for d, count in sorted(found.items())
            if count > 1
        ),
        *(
            f"{name}: {row[0]} has unknown state {row[-1]!r}"
            for row in rows
            if row[-1] not in DECISION_STATES
        ),
    ]
