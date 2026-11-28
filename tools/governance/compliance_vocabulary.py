"""Vocabularios y formatos compartidos de la matriz de cumplimiento.

Los usa `check_compliance` y los módulos que verifican los cambios
autorizados, los criterios de aceptación y las métricas. Cada vocabulario
corresponde a una regla escrita en la propia matriz (§1 y §2).
"""

import re

OBLIGATION_ID = re.compile(r"^I(\d)(\d)(\d)-(\d{2,3})[a-z]?$")
OBLIGATION_TOKEN = re.compile(r"\bI\d{3}-\d{2,3}[a-z]?\b")
VERSION = re.compile(r"^(\d+)\.(\d+)\.(\d+)$")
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
ALL_STATES = (*COMPLIANCE_STATES, NOT_APPLICABLE_STATE)
# Estados que afirman algo comprobado y por tanto citan su evidencia.
EVIDENCED_STATES = ("SATISFIED", "PARTIAL", "NONCOMPLIANT")
NO_VALUE = ("", "—")

# 1.2.1, §92: causas que justifican mantener `NOT_VERIFIED`. «Actividad no
# realizada» lleva a `PENDING` o `NONCOMPLIANT` y «verificación reproducible»
# obliga a ejecutarla: ninguna de las dos deja una obligación sin verificar.
NOT_VERIFIED_CLASSES = (
    "Evidencia no localizada",
    "Evidencia perdida",
    "Evidencia insuficiente",
    "Verificación no ejecutada",
    "Evidencia histórica irrecuperable",
)
# 1.2.1, §95: naturaleza de lo que falta en una obligación no satisfecha.
PENDING_CLASSES = (
    "Pendiente de la instrucción actual",
    "Pendiente de instrucciones anteriores",
    "Diferida deliberadamente",
    "Fuera del alcance actual",
    "Decisión del Responsable",
    "Bloqueo real",
)
CLASSIFIED_PENDING_STATES = ("PARTIAL", "PENDING", "DEFERRED")
DEFERRED_CLASS = "Diferida deliberadamente"
# 1.2.1, §93: un incumplimiento declara su acción correctiva.
CORRECTIVE_ACTION = "Acción correctiva:"


def state_of(cell: str) -> str:
    """Estado de una celda con o sin comillas invertidas."""
    return cell.strip().strip("`")


def version(text: str) -> tuple[int, int, int] | None:
    """Versión `X.Y.Z` como tupla comparable, o None si no lo es."""
    match = VERSION.match(text.strip())
    if match is None:
        return None
    major, minor, patch = (int(group) for group in match.groups())
    return major, minor, patch


def instruction_of(identifier: str) -> tuple[int, int, int] | None:
    """Instrucción de procedencia de una obligación (`I120-05a` → 1.2.0)."""
    match = OBLIGATION_ID.match(identifier)
    if match is None:
        return None
    major, minor, patch = (int(group) for group in match.groups()[:3])
    return major, minor, patch


def pending_class_problem(where: str, state: str, pending: str) -> str | None:
    """Clasificación ausente o incorrecta de lo que falta (§92, §93 y §95)."""
    if state == "NOT_VERIFIED" and not pending.startswith(NOT_VERIFIED_CLASSES):
        return f"{where} is NOT_VERIFIED without a §92 class in «Pendiente»"
    if state == "DEFERRED" and not pending.startswith(DEFERRED_CLASS):
        return f"{where} is DEFERRED without «{DEFERRED_CLASS}» in «Pendiente»"
    if state in CLASSIFIED_PENDING_STATES and not pending.startswith(PENDING_CLASSES):
        return f"{where} is {state} without a §95 class in «Pendiente»"
    if state == "NONCOMPLIANT" and CORRECTIVE_ACTION not in pending:
        return f"{where} is NONCOMPLIANT without «{CORRECTIVE_ACTION}»"
    return None
