r"""Verifica la coherencia del modelo de requisitos y genera sus vistas derivadas.

Las rutas son relativas a la raíz documental (`--documentation-root`, por
defecto DOCUMENTATION_ROOT de tools/documentation/layout.py: docs/source) y se
nombran sin sufijo: cada artefacto puede estar en Markdown (`.md`) o en
reStructuredText (`.rst`) durante la transición documental, nunca en los dos
(instrucción 1.2.1, §62 a §76). La lectura y la interpretación de formato
están en `tools/documentation/` (`source_documents.py`, `markdown_reader.py`,
`rst_reader.py`); la extracción de los artefactos, en `requirements_sources.py`;
aquí quedan la validación y la generación de vistas.

Comprobaciones (todas con stop-on-error en el código de salida):

1. Especificaciones: cada una tiene su título `UC-NN` (igual al número de su
   archivo) y su campo Estado, un flujo básico con pasos y una marca de estado
   válida en cada flujo alternativo y de excepción.
2. Identificadores: cada UC-NN, BR-NN, SUP-XNN, D-NN, R-NN y FR-NN.S citado en
   la documentación existe en su artefacto canónico (una especificación o el
   modelo para los casos de uso retirados, el catálogo de reglas, la
   especificación complementaria, el análisis (encabezado de tercer nivel
   «D-N.» o fila «D-N» de su tabla de resolución), la lista de riesgos y el
   catálogo de FR), y ninguno se define dos veces (casos de uso, BR fuera de
   «Reglas retiradas», SUP y encabezados de decisión). Las decisiones son D-N
   sin cero inicial: D-0N identifica los hallazgos de la auditoría previa a la
   aceptación, que no son decisiones.
3. Matriz de completitud (`completeness-matrix` en requirements/use-case-model)
   igual a la calculada a partir de las especificaciones.
4. Diseño y plataformas (architecture/03-target-architecture-and-evolution):
   las tablas `uc-realization` y `platform-applicability` tienen una fila por
   cada caso de uso aceptado o candidato, y solo esas, con estados de su
   vocabulario (DESIGN_STATES y PLATFORM_STATES). Un candidato tiene el estado
   de diseño «Candidato» y un aceptado no. «Disponible» en Windows CLI exige
   que el caso de uso tenga pruebas automáticas (campo Verificación).
5. Plan de E3: `iteration_plan.py`.
6. Registro de decisiones: `decision_register.py`.
7. Catálogo preliminar de FR (`functional-requirements` en
   requirements/functional-requirements): los FR derivados de los pasos del
   flujo básico cuyo sujeto es el sistema o un worker (FR-NN.S).
8. Trazabilidad descendente (requirements/traceability): cada caso de uso
   tiene al menos un requisito de negocio, un proceso y una capacidad que lo
   citan, y la matriz `traceability-matrix` coincide con la calculada.

Con --write, las tres vistas (3, 7 y 8) se reescriben entre sus marcas en el
formato del documento que las contiene (`generated_sections.py`). Los enlaces
y las anclas los comprueba `tools/documentation/check_links.py` (gate
`docs`); la matriz de cumplimiento, `tools/governance/check_compliance.py`.

Estado de un flujo: la marca explícita `[estado: IMPLEMENTACIÓN]` (código en
Markdown, literal en RST), con los sufijos opcionales `; condicionado` y
`; propuesto` en ese orden, justo después de su título en negrita.
IMPLEMENTACIÓN es implementado, parcial, defecto, divergente, ausente o sin
cualificar. Un flujo sin marca, o con un valor desconocido, es un error: el
estado nunca se deduce del texto libre.

Definición de un caso de uso: la primera palabra de su campo Estado (aceptado,
candidato, retirado...). Verificación: «prueba en desarrollo» si su campo
Verificación menciona pruebas automáticas; si no, «sin evidencia».

Uso, desde la raíz del repositorio:

    uv run python -m tools.requirements.check_requirements_model          # verificar
    uv run python -m tools.requirements.check_requirements_model --write  # regenerar
    uv run python -m tools.requirements.check_requirements_model --root RUTA \
        --documentation-root doc

Termina con 0 si todo es coherente y con 1 si no. Rehúsa con 2, sin emitir
veredicto, si no puede medir: falta una entrada canónica (README.md, la raíz
documental, el directorio de especificaciones, el modelo de casos de uso o un
catálogo), un artefacto está en dos formatos o en uno no reconocido, un
documento no se puede interpretar, o una población esperada está vacía
(especificaciones, pasos básicos, BR, SUP, D o R). Una población vacía no es
un modelo coherente, y un fallo del instrumento no es un defecto del modelo.
"""

import argparse
import sys
from collections import Counter
from pathlib import Path

from tools.documentation.document_structure import InterpretationError
from tools.documentation.generated_sections import GeneratedTable, View, view_problems
from tools.documentation.layout import DOCUMENTATION_ROOT
from tools.documentation.source_documents import UnresolvedSourceError
from tools.requirements.decision_register import decision_problems
from tools.requirements.iteration_plan import plan_problems
from tools.requirements.requirements_sources import (
    BUSINESS_REQUIREMENTS,
    CAPABILITIES,
    DESIGN,
    FLOW_STATES,
    FUNCTIONAL,
    PROCESSES,
    REFERENCES,
    TRACEABILITY,
    USE_CASE_MODEL,
    MissingSourceError,
    Sources,
    UseCaseCounts,
    defined_identifiers,
    definitions,
    functional_requirements,
    population_summary,
    refusal_reasons,
    region_rows,
    relation_rows,
    use_case_rows,
    use_cases_in,
)

__all__ = ["main", "use_cases_in"]

MATRIX_TABLE = "completeness-matrix"
FUNCTIONAL_TABLE = "functional-requirements"
TRACEABILITY_TABLE = "traceability-matrix"
REALIZATION_TABLE = "uc-realization"
APPLICABILITY_TABLE = "platform-applicability"
DESIGN_STATES = ("Realizado", "Definido", "Condicionado", "Candidato")
CANDIDATE_DESIGN_STATE = "Candidato"
PLATFORM_STATES = (
    "Disponible",
    "Parcial",
    "Futura",
    "Restringida",
    "No demostrada",
    "No aplicable",
)
PLATFORMS = ("Windows CLI", "Windows GUI", "Android", "iOS")
REFUSED = 2


def duplicate_definition_problems(sources: Sources) -> list[str]:
    """Identificadores definidos más de una vez en su artefacto canónico."""
    return [
        f"{source}: {identifier} defined {count} times"
        for source, identifiers in definitions(sources).items()
        for identifier, count in sorted(Counter(identifiers).items())
        if count > 1
    ]


def identifier_problems(sources: Sources) -> list[str]:
    """Referencias a identificadores que no están definidos."""
    defined = defined_identifiers(sources)
    problems: list[str] = []
    for path in sources.documents():
        text = path.read_text("utf-8")
        for kind, pattern in REFERENCES.items():
            for value in sorted(set(pattern.findall(text)) - defined[kind]):
                prefix = "SUP-" if kind == "SUP" else f"{kind}-"
                problems.append(f"{sources.relative(path)}: undefined {prefix}{value}")
    return problems


def completeness_matrix(sources: Sources) -> View:
    """Vista de la matriz de completitud."""
    rows = use_case_rows(sources)
    header = (
        "UC",
        "Definición",
        "Alternativos",
        "Excepciones",
        *(state.capitalize() for state in FLOW_STATES),
        "Condicionados",
        "Propuestos",
        "Reglas",
        "Suplementarios",
        "Criterios",
        "Verificación",
        "Necesita Windows",
    )
    body = [
        (
            row.identifier,
            row.definition,
            str(row.alternatives),
            str(row.exceptions),
            *(str(row.states[state]) for state in FLOW_STATES),
            str(row.conditioned),
            str(row.proposed),
            str(row.rules),
            str(row.supplementary),
            str(row.criteria),
            row.verification,
            "Sí" if row.needs_windows else "No",
        )
        for row in rows
    ]
    totals = (
        "**Total**",
        f"**{len(rows)}**",
        f"**{sum(row.alternatives for row in rows)}**",
        f"**{sum(row.exceptions for row in rows)}**",
        *(f"**{sum(row.states[state] for row in rows)}**" for state in FLOW_STATES),
        f"**{sum(row.conditioned for row in rows)}**",
        f"**{sum(row.proposed for row in rows)}**",
        "—",
        "—",
        f"**{sum(row.criteria for row in rows)}**",
        f"**{sum(row.verification != 'sin evidencia' for row in rows)} con prueba**",
        f"**{sum(row.needs_windows for row in rows)} de {len(rows)}**",
    )
    return View((GeneratedTable(header, (*body, totals)),))


def functional_requirements_catalog(sources: Sources) -> View:
    """Vista del catálogo preliminar de FR."""
    requirements, steps = functional_requirements(sources)
    use_cases = {requirement.use_case for requirement in requirements}
    summary = (
        f"Pasos de flujos básicos: **{steps}**. FR derivados (pasos con el "
        f"sistema como sujeto): **{len(requirements)}**, de **{len(use_cases)}** "
        "casos de uso."
    )
    rows = tuple(
        (
            requirement.identifier,
            f"{requirement.use_case} paso {requirement.step}",
            requirement.capability,
            requirement.definition,
            "pendiente" if requirement.basic_pending else "implementado",
        )
        for requirement in requirements
    )
    header = (
        "FR",
        "Origen",
        "Capacidad (paso del sistema)",
        "Definición del UC",
        "Flujo básico",
    )
    return View((summary, GeneratedTable(header, rows)))


def related(rows: dict[str, set[str]], use_case: str) -> list[str]:
    """Identificadores de las filas que citan un caso de uso."""
    return sorted(identifier for identifier, cited in rows.items() if use_case in cited)


def traceability_rows(
    sources: Sources,
) -> list[tuple[UseCaseCounts, list[str], list[str], list[str]]]:
    """Por caso de uso: sus conteos, BReq, procesos y capacidades relacionados."""
    business = relation_rows(sources, BUSINESS_REQUIREMENTS, "BReq-")
    processes = relation_rows(sources, PROCESSES, "P")
    capabilities = relation_rows(sources, CAPABILITIES, "C")
    return [
        (
            row,
            related(business, row.identifier),
            related(processes, row.identifier),
            related(capabilities, row.identifier),
        )
        for row in use_case_rows(sources)
    ]


def traceability_matrix(sources: Sources) -> View:
    """Vista de la matriz descendente por caso de uso."""
    requirements, _ = functional_requirements(sources)
    fr_counts = Counter(requirement.use_case for requirement in requirements)
    header = (
        "UC",
        "Definición",
        "BReq",
        "Procesos",
        "Capacidades",
        "Alternativos",
        "Excepciones",
        "FR",
        "Criterios",
        "Flujo básico",
        "Verificación",
    )
    rows = tuple(
        (
            row.identifier,
            row.definition,
            ", ".join(business) or "—",
            ", ".join(processes) or "—",
            ", ".join(capabilities) or "—",
            str(row.alternatives),
            str(row.exceptions),
            str(fr_counts[row.identifier]),
            str(row.criteria),
            "pendiente" if row.basic_pending else "implementado",
            row.verification,
        )
        for row, business, processes, capabilities in traceability_rows(sources)
    )
    return View((GeneratedTable(header, rows),))


def generated_problems(
    sources: Sources, stem: Path, name: str, view: View, *, write: bool
) -> list[str]:
    """Vista publicada frente a la calculada; falta el documento: falta la vista."""
    path = sources.path(stem)
    if path is None:
        return [f"{sources.display(stem)}: missing"]
    relative = path.relative_to(sources.root)
    return view_problems(sources.root, relative, name, view, write=write)


def traceability_problems(sources: Sources, *, write: bool) -> list[str]:
    """Casos de uso sin relación descendente y matriz desactualizada."""
    if sources.path(TRACEABILITY) is None:
        return []
    problems = [
        f"{row.identifier} has no {name}"
        for row, *relations in traceability_rows(sources)
        for name, values in zip(
            ("business requirement", "process", "capability"), relations, strict=True
        )
        if not values
    ]
    return problems + generated_problems(
        sources,
        TRACEABILITY,
        TRACEABILITY_TABLE,
        traceability_matrix(sources),
        write=write,
    )


def coverage_problems(
    design: str, name: str, rows: list[list[str]], accepted: set[str]
) -> list[str]:
    """Casos de uso aceptados o candidatos ausentes, repetidos o desconocidos."""
    found = Counter(row[0] for row in rows)
    return [
        *(f"{design}: {name} lacks {uc}" for uc in sorted(accepted - set(found))),
        *(
            f"{design}: {name} repeats {uc}"
            for uc, count in sorted(found.items())
            if count > 1
        ),
        *(
            f"{design}: {name} has {uc}, which is not an accepted or candidate use case"
            for uc in sorted(set(found) - accepted)
        ),
    ]


def realization_problems(
    design: str, rows: list[list[str]], accepted: set[str], candidates: set[str]
) -> list[str]:
    """Cobertura y estados de diseño de la tabla de realización."""
    problems = coverage_problems(design, REALIZATION_TABLE, rows, accepted | candidates)
    problems += [
        f"{design}: {row[0]} has unknown design state {row[-1]!r}"
        for row in rows
        if row[-1] not in DESIGN_STATES
    ]
    problems += [
        f"{design}: {row[0]} must be {CANDIDATE_DESIGN_STATE!r} only if it is"
        " a candidate"
        for row in rows
        if (row[0] in candidates) != (row[-1] == CANDIDATE_DESIGN_STATE)
    ]
    return problems


def applicability_problems(
    design: str,
    rows: list[list[str]],
    use_cases: dict[str, UseCaseCounts],
    expected: set[str],
) -> list[str]:
    """Cobertura y estados de la aplicabilidad por plataforma."""
    problems = coverage_problems(design, APPLICABILITY_TABLE, rows, expected)
    for row in rows:
        for platform, state in zip(
            PLATFORMS, row[1 : 1 + len(PLATFORMS)], strict=False
        ):
            if state not in PLATFORM_STATES:
                problems.append(
                    f"{design}: {row[0]} has unknown {platform} state {state!r}"
                )
        use_case = use_cases.get(row[0])
        if (
            row[1] == "Disponible"
            and use_case is not None
            and use_case.verification == "sin evidencia"
        ):
            problems.append(
                f"{design}: {row[0]} is Disponible on Windows CLI without automated"
                " tests"
            )
    return problems


def design_problems(sources: Sources) -> list[str]:
    """Cobertura y estados de la realización y de la aplicabilidad por plataforma."""
    document = sources.document(DESIGN)
    design = sources.display(DESIGN)
    if document is None:
        return [f"{design}: missing"]
    use_cases = {row.identifier: row for row in use_case_rows(sources)}
    candidates = {uc for uc, row in use_cases.items() if row.definition == "candidato"}
    accepted = {uc for uc, row in use_cases.items() if row.definition == "aceptado"}
    problems: list[str] = []
    realization = region_rows(document, REALIZATION_TABLE, use_cases_only=True)
    if realization is None:
        problems.append(f"{design}: missing {REALIZATION_TABLE} markers")
    else:
        problems += realization_problems(design, realization, accepted, candidates)
    applicability = region_rows(document, APPLICABILITY_TABLE, use_cases_only=True)
    if applicability is None:
        return [*problems, f"{design}: missing {APPLICABILITY_TABLE} markers"]
    return problems + applicability_problems(
        design, applicability, use_cases, accepted | candidates
    )


def model_problems(sources: Sources, *, write: bool) -> list[str]:
    """Todas las comprobaciones, en orden."""
    rows, specification_problems = sources.use_cases()
    return [
        *specification_problems,
        *(problem for row in rows for problem in row.problems),
        *identifier_problems(sources),
        *duplicate_definition_problems(sources),
        *generated_problems(
            sources,
            USE_CASE_MODEL,
            MATRIX_TABLE,
            completeness_matrix(sources),
            write=write,
        ),
        *generated_problems(
            sources,
            FUNCTIONAL,
            FUNCTIONAL_TABLE,
            functional_requirements_catalog(sources),
            write=write,
        ),
        *traceability_problems(sources, write=write),
        *design_problems(sources),
        *plan_problems(sources),
        *decision_problems(sources),
    ]


def refuse(reasons: list[str]) -> int:
    """Informa de los motivos y rehúsa sin veredicto."""
    for reason in reasons:
        print(reason)
    print("requirements model: REFUSED (no verdict emitted)")
    return REFUSED


def main(argv: list[str] | None = None) -> int:
    """Ejecuta las verificaciones: 0 coherente, 1 incoherente, 2 sin veredicto."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument(
        "--documentation-root",
        type=Path,
        default=DOCUMENTATION_ROOT,
        help=f"relative to --root (default: {DOCUMENTATION_ROOT.as_posix()})",
    )
    parser.add_argument(
        "--write", action="store_true", help="regenerate the generated sections"
    )
    arguments = parser.parse_args(argv)
    sources = Sources(arguments.root, arguments.documentation_root)
    reasons = refusal_reasons(sources)
    if reasons:
        return refuse(reasons)
    try:
        summary = population_summary(sources)
        problems = model_problems(sources, write=arguments.write)
    except (InterpretationError, UnresolvedSourceError, MissingSourceError) as error:
        return refuse([str(error)])
    for problem in problems:
        print(problem)
    print(
        "population: " + ", ".join(f"{count} {name}" for name, count in summary.items())
    )
    print(
        "requirements model: " + ("OK" if not problems else f"{len(problems)} problems")
    )
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
