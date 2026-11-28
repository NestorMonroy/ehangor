"""Incumplimientos de la matriz de cumplimiento y su estado de resolución.

Instrucción 1.2.1, §93, e instrucción 1.3.0, §106. Cada obligación
`NONCOMPLIANT` tiene un registro propio en la tabla entre
`compliance-noncompliance:start` y `compliance-noncompliance:end`, que
distingue el incumplimiento ocurrido (causa, alcance, evidencia), su
consecuencia, la corrección, la acción preventiva, el estado de resolución y
la aplicabilidad actual.

El estado de resolución no es un veredicto. Una restricción o una conducta de
una ejecución se evalúa solo en esa ejecución (§1 de la matriz): si su
corrección y su prevención se aplicaron y se verificaron, el incumplimiento
queda «Resuelto» y la obligación sigue `NONCOMPLIANT`, porque el antecedente
no se borra; «Abierto» es lo que aún exige trabajo. Así un antecedente
resuelto no figura como trabajo operativo abierto y un incumplimiento no se
resuelve con un simple cambio de estado.

La tabla es opcional; si existe, el verificador comprueba:

1. Cada obligación `NONCOMPLIANT` tiene un registro, y cada registro remite a
   una obligación que existe, una sola vez.
2. La resolución pertenece al vocabulario; «Abierto» solo corresponde a una
   obligación `NONCOMPLIANT`; «Resuelto» exige una acción preventiva y una
   verificación declaradas.
3. El «Estado resultante» empieza por el estado vigente de la obligación, de
   modo que el registro no puede contradecir el veredicto del §4.
"""

from collections import Counter

from tools.governance.compliance_vocabulary import NO_VALUE, state_of

NONCOMPLIANCE_TABLE = "compliance-noncompliance"
NONCOMPLIANCE_COLUMNS = 12
NONCOMPLIANT = "NONCOMPLIANT"
OPEN = "Abierto"
RESOLVED = "Resuelto"
RESOLUTIONS = (OPEN, RESOLVED)
# Valores que no declaran una acción ni una verificación.
NOTHING = (*NO_VALUE, "Ninguna", "Ninguno")
PREVENTIVE, VERIFICATION, RESOLUTION, CURRENT, RESULTING = 6, 8, 9, 10, 11


def resulting_state(cell: str) -> str:
    """Estado con el que empieza la celda («``NONCOMPLIANT``: …» → NONCOMPLIANT)."""
    words = state_of(cell).replace("`", " ").split()
    return words[0].rstrip(":,") if words else ""


def record_problems(name: str, record: list[str], states: dict[str, str]) -> list[str]:
    """Obligación, resolución y estado resultante de un registro."""
    if len(record) != NONCOMPLIANCE_COLUMNS:
        return [f"{name}: noncompliance {record[0]} has {len(record)} columns"]
    identifier = record[0]
    state = states.get(identifier)
    if state is None:
        return [f"{name}: noncompliance {identifier} refers to a missing obligation"]
    problems: list[str] = []
    resolution = record[RESOLUTION]
    if resolution not in RESOLUTIONS:
        problems.append(
            f"{name}: noncompliance {identifier} has unknown resolution {resolution!r}"
        )
    if resolution == OPEN and state != NONCOMPLIANT:
        problems.append(
            f"{name}: noncompliance {identifier} is {OPEN}"
            f" but the obligation is {state}"
        )
    if resolution == RESOLVED and (
        record[PREVENTIVE] in NOTHING or record[VERIFICATION] in NOTHING
    ):
        problems.append(
            f"{name}: noncompliance {identifier} is {RESOLVED} without a preventive"
            " action and its verification"
        )
    if record[CURRENT] in NO_VALUE:
        problems.append(
            f"{name}: noncompliance {identifier} does not state its current"
            " applicability"
        )
    if resulting_state(record[RESULTING]) != state:
        problems.append(
            f"{name}: noncompliance {identifier} gives a resulting state that is not"
            f" the obligation's ({state})"
        )
    return problems


def noncompliance_problems(
    name: str, records: list[list[str]], rows: list[list[str]]
) -> list[str]:
    """Registros coherentes con las obligaciones `NONCOMPLIANT` del §4.

    La tabla solo es opcional si no hay obligaciones `NONCOMPLIANT`: un
    incumplimiento sin registro falla aunque falte la tabla entera (sin esa
    regla, borrar la tabla ocultaba los registros, QA130-03).
    """
    states = {row[0]: state_of(row[5]) for row in rows}
    problems: list[str] = []
    for record in records:
        problems += record_problems(name, record, states)
    counts = Counter(record[0] for record in records)
    problems.extend(
        f"{name}: noncompliance {identifier} is listed {count} times"
        for identifier, count in sorted(counts.items())
        if count > 1
    )
    problems.extend(
        f"{name}: {identifier} is {NONCOMPLIANT} without a noncompliance record"
        for identifier, state in states.items()
        if state == NONCOMPLIANT and identifier not in counts
    )
    return problems
