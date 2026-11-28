"""Cambios autorizados de las instrucciones y vigencia de las obligaciones.

Instrucción 1.2.1, §9 y §10. Un cambio autorizado (excepción, modificación o
sustitución) es un registro propio de la tabla entre
`<!-- compliance-changes:start -->` y `<!-- compliance-changes:end -->`, con
identificador `AC-NN`, las obligaciones que afecta, su procedencia, su
autoridad, su alcance y su vigencia (`Desde` y `Hasta`, en versiones de
instrucción). La obligación original no se reescribe: conserva su texto, su
procedencia y su veredicto, y cita el cambio.

La vigencia no es un estado de cumplimiento: se deriva de los cambios. Un cambio
**cubre** una obligación si su vigencia incluye la instrucción de la que procede
la obligación (la ejecución que su veredicto evalúa); si empieza después, el
veredicto histórico se conserva y la obligación figura como cambiada después de
su ejecución.
"""

import re
from dataclasses import dataclass

from tools.governance.compliance_vocabulary import (
    NO_VALUE,
    NOT_APPLICABLE_STATE,
    OBLIGATION_TOKEN,
    instruction_of,
    state_of,
    version,
)

CHANGES_TABLE = "compliance-changes"
CHANGE_COLUMNS = 9
CHANGE_ID = re.compile(r"^AC-\d{2}$")
CHANGE_TOKEN = re.compile(r"\bAC-\d{2}\b")
EXCEPTION = "Excepción"
MODIFICATION = "Modificación"
SUBSTITUTION = "Sustitución"
CHANGE_TYPES = (EXCEPTION, MODIFICATION, SUBSTITUTION)
OPEN_END = "—"
# Veredictos incompatibles con un cambio que cubre la ejecución evaluada: una
# obligación sustituida no se incumple ni queda pendiente, y la conducta que
# una excepción autoriza no es un incumplimiento.
FORBIDDEN_WHEN_COVERED = {
    SUBSTITUTION: ("NONCOMPLIANT", "PENDING", NOT_APPLICABLE_STATE),
    EXCEPTION: ("NONCOMPLIANT", NOT_APPLICABLE_STATE),
    MODIFICATION: (NOT_APPLICABLE_STATE,),
}
UNCHANGED = "Vigente sin cambios"
CHANGED_LATER = "Cambiada después de su ejecución"
COVERED_VALIDITY = {
    SUBSTITUTION: "Sustituida en su ejecución",
    EXCEPTION: "Exceptuada en su ejecución",
    MODIFICATION: "Modificada en su ejecución",
}
VALIDITY_ORDER = (
    UNCHANGED,
    COVERED_VALIDITY[EXCEPTION],
    COVERED_VALIDITY[MODIFICATION],
    COVERED_VALIDITY[SUBSTITUTION],
    CHANGED_LATER,
)


@dataclass(frozen=True)
class AuthorizedChange:
    """Cambio autorizado tal como lo registra la matriz."""

    identifier: str
    kind: str
    affected: tuple[str, ...]
    since: tuple[int, int, int]
    until: tuple[int, int, int] | None

    def covers(self, obligation: str) -> bool:
        """True si la vigencia incluye la instrucción de la obligación."""
        instruction = instruction_of(obligation)
        if instruction is None or instruction < self.since:
            return False
        return self.until is None or instruction <= self.until


def change_row_problems(name: str, row: list[str], known: set[str]) -> list[str]:
    """Formato, vocabulario, referencias y vigencia de un cambio autorizado."""
    if len(row) != CHANGE_COLUMNS:
        return [f"{name}: change {row[0]} has {len(row)} columns"]
    identifier, kind, affected = row[0], row[1], row[2]
    problems: list[str] = []
    if not CHANGE_ID.match(identifier):
        problems.append(f"{name}: invalid change id {identifier!r}")
    if kind not in CHANGE_TYPES:
        problems.append(f"{name}: {identifier} has unknown change type {kind!r}")
    targets = OBLIGATION_TOKEN.findall(affected)
    if not targets:
        problems.append(f"{name}: {identifier} affects no obligation")
    problems.extend(
        f"{name}: {identifier} affects {target}, which is not an obligation"
        for target in targets
        if target not in known
    )
    problems.extend(
        f"{name}: {identifier} has no {label}"
        for label, cell in (("provenance", row[3]), ("authority", row[4]))
        if cell in NO_VALUE
    )
    problems.extend(period_problems(name, row))
    if row[8] in NO_VALUE:
        problems.append(f"{name}: {identifier} has no evidence")
    return problems


def period_problems(name: str, row: list[str]) -> list[str]:
    """`Desde` es una versión; `Hasta` es una versión posterior o «—»."""
    since = version(row[6])
    if since is None:
        return [f"{name}: {row[0]} has an invalid «Desde» {row[6]!r}"]
    if row[7] == OPEN_END:
        return []
    until = version(row[7])
    if until is None:
        return [f"{name}: {row[0]} has an invalid «Hasta» {row[7]!r}"]
    if until < since:
        return [f"{name}: {row[0]} ends before it starts"]
    return []


def authorized_changes(rows: list[list[str]]) -> list[AuthorizedChange]:
    """Cambios bien formados; los mal formados los informa la verificación."""
    changes: list[AuthorizedChange] = []
    for row in rows:
        if len(row) != CHANGE_COLUMNS or row[1] not in CHANGE_TYPES:
            continue
        since = version(row[6])
        if since is None:
            continue
        changes.append(
            AuthorizedChange(
                identifier=row[0],
                kind=row[1],
                affected=tuple(OBLIGATION_TOKEN.findall(row[2])),
                since=since,
                until=None if row[7] == OPEN_END else version(row[7]),
            )
        )
    return changes


def changes_problems(
    name: str, rows: list[list[str]], obligations: list[list[str]]
) -> list[str]:
    """Cambios válidos, citados por sus obligaciones y veredictos coherentes."""
    known = {row[0] for row in obligations}
    problems: list[str] = []
    for row in rows:
        problems += change_row_problems(name, row, known)
    identifiers = [row[0] for row in rows]
    problems.extend(
        f"{name}: change {identifier} is listed {identifiers.count(identifier)} times"
        for identifier in sorted(set(identifiers))
        if identifiers.count(identifier) > 1
    )
    changes = authorized_changes(rows)
    problems += citation_problems(name, obligations, changes, set(identifiers))
    problems += verdict_problems(name, obligations, changes)
    return problems


def citation_problems(
    name: str,
    obligations: list[list[str]],
    changes: list[AuthorizedChange],
    registered: set[str],
) -> list[str]:
    """Cada obligación cita los cambios que la afectan y solo cambios que existen."""
    problems: list[str] = []
    for row in obligations:
        cited = set(CHANGE_TOKEN.findall(" ".join(row[1:])))
        problems.extend(
            f"{name}: {row[0]} cites {change}, which is not a registered change"
            for change in sorted(cited - registered)
        )
        problems.extend(
            f"{name}: {row[0]} is affected by {change.identifier} but does not cite it"
            for change in changes
            if row[0] in change.affected and change.identifier not in cited
        )
    return problems


def verdict_problems(
    name: str, obligations: list[list[str]], changes: list[AuthorizedChange]
) -> list[str]:
    """Veredictos que confunden la vigencia con el cumplimiento."""
    problems: list[str] = []
    for row in obligations:
        state = state_of(row[5])
        problems.extend(
            f"{name}: {row[0]} is {state} but {change.identifier} "
            f"({change.kind}) covers its execution"
            for change in changes
            if row[0] in change.affected
            and change.covers(row[0])
            and state in FORBIDDEN_WHEN_COVERED[change.kind]
        )
    return problems


def validity(obligation: str, changes: list[AuthorizedChange]) -> str:
    """Vigencia derivada: sin cambios, cubierta por un cambio o cambiada después."""
    affecting = [change for change in changes if obligation in change.affected]
    covering = {change.kind for change in affecting if change.covers(obligation)}
    for kind in (SUBSTITUTION, EXCEPTION, MODIFICATION):
        if kind in covering:
            return COVERED_VALIDITY[kind]
    return CHANGED_LATER if affecting else UNCHANGED
