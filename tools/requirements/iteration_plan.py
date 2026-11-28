"""Plan de E3: cobertura de los flujos pendientes, unidades y estrategias.

Comprueba `project-management/iteration-plan-e3` (Markdown o RST):

- La tabla entre las marcas `e3-coverage` asigna una sola unidad a cada flujo
  no implementado de cada caso de uso aceptado o candidato, y «Básico» a los
  casos cuyo campo Estado dice «Implementación: ausente» o «parcial»; no asigna
  flujos implementados ni inexistentes.
- Cada fila tiene un estado de planificación (`PLANNING_STATES`) y su
  justificación: «Planificado» exige una unidad de la tabla de dependencias;
  «Futuro» y «Candidato», la unidad «—» y un horizonte H<n> de la hoja de ruta;
  «Bloqueado», una decisión D-n pendiente en el registro; «No aplicable», la
  unidad «—» y un motivo. Los flujos propuestos y todos los de un candidato
  son «Candidato»; los aprobados de un caso aceptado, cualquier otro.
- La tabla entre las marcas `e3-dependencies` define las unidades y sus
  dependencias, sin ciclos ni unidades desconocidas, y cada unidad tiene algún
  flujo «Planificado».
- Cada regla aprobada sin implementar o propuesta, y cada requisito
  suplementario pendiente, aparece en el plan; una regla propuesta no está
  también entre las aprobadas y un requisito propuesto no se declara aceptado.

Es consistencia documental de gestión, no evidencia de implementación, y una
responsabilidad separada del verificador del modelo de requisitos (inventario
de mecanismos, §6): cambia con el plan. Lo ejecuta
`check_requirements_model.py` en el gate `requirements` porque necesita los
flujos que interpreta la biblioteca del modelo (`requirements_sources.py`).
"""

import re
from collections import Counter

from tools.requirements.decision_register import pending_decisions
from tools.requirements.requirements_sources import (
    APPROVED_PENDING_RULES,
    BUSINESS_RULES,
    CURRENT_RULES,
    PLAN,
    PROPOSED_RULES,
    SUPPLEMENTARY,
    Sources,
    UseCaseCounts,
    horizons,
    pending_identifiers,
    region_rows,
    rules_in,
    supplementary_statuses,
    use_case_rows,
)

COVERAGE_TABLE = "e3-coverage"
DEPENDENCY_TABLE = "e3-dependencies"
PLANNED = "Planificado"
CANDIDATE_PLANNING = "Candidato"
BLOCKED = "Bloqueado"
NOT_APPLICABLE = "No aplicable"
PLANNING_STATES = (PLANNED, "Futuro", CANDIDATE_PLANNING, BLOCKED, NOT_APPLICABLE)
NO_UNIT = "—"
BASIC_FLOW = "Básico"
HORIZON = re.compile(r"\bH\d+\b")
DECISION = re.compile(r"\bD-\d+\b")


def has_cycle(edges: dict[str, set[str]]) -> bool:
    """Indica si el grafo de dependencias tiene un ciclo."""
    visiting: set[str] = set()
    done: set[str] = set()

    def visit(node: str) -> bool:
        if node in done:
            return False
        if node in visiting:
            return True
        visiting.add(node)
        cyclic = any(visit(target) for target in edges.get(node, set()))
        visiting.discard(node)
        done.add(node)
        return cyclic

    return any(visit(node) for node in edges)


def dependency_problems(
    plan: str, dependencies: list[list[str]]
) -> tuple[dict[str, set[str]], list[str]]:
    """Unidades del plan, dependencias hacia unidades desconocidas y ciclos."""
    edges: dict[str, set[str]] = {}
    for row in dependencies:
        edges.setdefault(row[0], set())
        if row[1] != NO_UNIT:
            edges[row[0]].update(unit.strip() for unit in row[1].split(","))
    problems = [
        f"{plan}: {unit} depends on unknown unit {target}"
        for unit, targets in sorted(edges.items())
        for target in sorted(targets)
        if target not in edges
    ]
    if has_cycle(edges):
        problems.append(f"{plan}: the unit dependencies have a cycle")
    return edges, problems


def planning_row_problems(
    prefix: str, row: list[str], units: set[str], context: tuple[set[str], set[str]]
) -> list[str]:
    """Estado de planificación de una fila coherente con su unidad y su motivo."""
    roadmap, pending = context
    _identifier, _flows, unit, *rest = row
    state = rest[0] if rest else ""
    reason = rest[1] if len(rest) > 1 else ""
    if state not in PLANNING_STATES:
        return [f"{prefix} has unknown planning state {state!r}"]
    if state == PLANNED:
        return (
            [] if unit in units else [f"{prefix} is {PLANNED} with unknown unit {unit}"]
        )
    if state == BLOCKED:
        problems = (
            [] if unit in units | {NO_UNIT} else [f"{prefix} uses unknown unit {unit}"]
        )
        if not set(DECISION.findall(reason)) & pending:
            problems.append(f"{prefix} is {BLOCKED} without a pending decision")
        return problems
    problems = [] if unit == NO_UNIT else [f"{prefix} is {state} but names unit {unit}"]
    if state == NOT_APPLICABLE:
        if reason in ("", NO_UNIT):
            problems.append(f"{prefix} is {NOT_APPLICABLE} without a reason")
    elif not set(HORIZON.findall(reason)) & roadmap:
        problems.append(f"{prefix} is {state} without a roadmap horizon")
    return problems


def flow_coverage_problems(
    sources: Sources, plan: str, coverage: list[list[str]], units: set[str]
) -> list[str]:
    """Cada flujo pendiente con una fila y un estado de planificación coherente."""
    context = horizons(sources), pending_decisions(sources)
    problems: list[str] = []
    assigned: dict[str, Counter[str]] = {}
    states: dict[tuple[str, str], str] = {}
    for row in coverage:
        identifier, flows = row[0], row[1]
        problems += planning_row_problems(f"{plan}: {identifier}", row, units, context)
        names = [flow.strip() for flow in flows.split(",")]
        assigned.setdefault(identifier, Counter()).update(names)
        state = row[3] if len(row) > 3 else ""
        states.update({(identifier, name): state for name in names})
    for use_case in use_case_rows(sources):
        if use_case.definition in ("aceptado", "candidato"):
            problems += use_case_coverage_problems(
                plan, use_case, assigned.get(use_case.identifier, Counter())
            )
            problems += candidate_planning_problems(plan, use_case, states)
    planned_units = {row[2] for row in coverage if len(row) > 3 and row[3] == PLANNED}
    problems += [
        f"{plan}: {unit} has no {PLANNED} flow"
        for unit in sorted(units - planned_units)
    ]
    return problems


def candidate_flows(use_case: UseCaseCounts) -> set[str]:
    """Flujos pendientes de aprobación: propuestos, o todos los de un candidato."""
    if use_case.definition == "candidato":
        flows = set(use_case.pending_flows) | set(use_case.proposed_flows)
        return flows | ({BASIC_FLOW} if use_case.basic_pending else set())
    return set(use_case.proposed_flows)


def candidate_planning_problems(
    plan: str, use_case: UseCaseCounts, states: dict[tuple[str, str], str]
) -> list[str]:
    """Propuestas con un estado distinto de Candidato y aprobados como Candidato."""
    pending_approval = candidate_flows(use_case)
    problems = []
    for (identifier, flow), state in sorted(states.items()):
        if identifier != use_case.identifier or state not in PLANNING_STATES:
            continue
        if flow in pending_approval and state != CANDIDATE_PLANNING:
            problems.append(
                f"{plan}: {identifier} {flow} awaits approval and must be"
                f" {CANDIDATE_PLANNING}"
            )
        elif flow not in pending_approval and state == CANDIDATE_PLANNING:
            problems.append(
                f"{plan}: {identifier} {flow} is approved and cannot be"
                f" {CANDIDATE_PLANNING}"
            )
    return problems


def use_case_coverage_problems(
    plan: str, use_case: UseCaseCounts, found: Counter[str]
) -> list[str]:
    """Flujos pendientes sin unidad, repetidos o que no están pendientes."""
    expected = set(use_case.pending_flows) | set(use_case.proposed_flows)
    if use_case.basic_pending:
        expected.add(BASIC_FLOW)
    identifier = use_case.identifier
    return [
        *(
            f"{plan}: {identifier} {flow} has no unit"
            for flow in sorted(expected - set(found))
        ),
        *(
            f"{plan}: {identifier} {flow} is assigned twice"
            for flow, count in sorted(found.items())
            if count > 1
        ),
        *(
            f"{plan}: {identifier} {flow} is implemented or does not exist"
            for flow in sorted(set(found) - expected)
        ),
    ]


def proposal_problems(sources: Sources) -> list[str]:
    """Propuestas mezcladas con requisitos aprobados."""
    approved = rules_in(sources, APPROVED_PENDING_RULES, CURRENT_RULES)
    proposed = rules_in(sources, PROPOSED_RULES)
    rules = sources.display(BUSINESS_RULES)
    supplementary = sources.display(SUPPLEMENTARY)
    problems = [
        f"{rules}: {rule} is both proposed and approved"
        for rule in sorted(approved & proposed)
    ]
    problems += [
        f"{supplementary}: {identifier} is both proposed and accepted"
        for identifier, status in supplementary_statuses(sources)
        if re.search(r"propuesto", status, re.IGNORECASE)
        and re.search(r"\baceptado\b", status, re.IGNORECASE)
    ]
    return problems


def plan_problems(sources: Sources) -> list[str]:
    """Cobertura de los flujos, grafo de unidades y requisitos del plan de E3."""
    document = sources.document(PLAN)
    plan = sources.display(PLAN)
    if document is None:
        return [f"{plan}: missing"]
    dependencies = region_rows(document, DEPENDENCY_TABLE)
    coverage = region_rows(document, COVERAGE_TABLE)
    if dependencies is None or coverage is None:
        return [f"{plan}: missing {DEPENDENCY_TABLE} or {COVERAGE_TABLE} markers"]
    edges, problems = dependency_problems(plan, dependencies)
    problems += flow_coverage_problems(sources, plan, coverage, set(edges))
    rules, supplementary = pending_identifiers(sources)
    mentioned = set(re.findall(r"\b(?:BR|SUP)-[A-Z]*\d{2}\b", document.text))
    problems += [
        f"{plan}: {identifier} has no strategy in the plan"
        for identifier in sorted((rules | supplementary) - mentioned)
    ]
    return problems + proposal_problems(sources)
