"""Verifica la coherencia del modelo de requisitos y genera su matriz de completitud.

Comprobaciones (todas con stop-on-error en el código de salida):

1. Enlaces: cada enlace relativo de Markdown en docs/source/ y README.md apunta
   a un archivo existente y, si lleva ancla, a un encabezado de ese archivo
   (con las reglas de anclas de GitHub). El material de terceros de
   docs/source/knowledge-base/references/ se informa aparte y no hace fallar
   la verificación: no se modifica.
2. Identificadores: cada UC-NN, BR-NN, SUP-XNN, D-NN y R-NN citado en docs/source/
   existe en su artefacto canónico (una especificación o el modelo para los
   casos de uso retirados, el catálogo de reglas, la especificación
   complementaria, el análisis (encabezado «### D-N.» o fila «| D-N» de su tabla de
   resolución) y la lista de riesgos), y ninguno se define dos veces (casos de
   uso, BR fuera de «Reglas retiradas», SUP y encabezados de decisión). Las
   decisiones son D-N
   sin cero inicial: D-0N identifica los hallazgos de la auditoría previa a la
   aceptación, que no son decisiones.
3. Matriz de completitud: la tabla entre los marcadores
   <!-- completeness-matrix:start --> y <!-- completeness-matrix:end --> de
   docs/source/requirements/use-case-model.md coincide con la que se calcula
   a partir de las especificaciones. Con --write, la reescribe.
4. Diseño y plataformas: en
   docs/source/architecture/03-target-architecture-and-evolution.md, las tablas
   entre <!-- uc-realization:start --> y <!-- uc-realization:end -->
   y entre <!-- platform-applicability:start --> y
   <!-- platform-applicability:end --> tienen una fila por cada caso de uso
   aceptado o candidato, y solo esas, con estados de su vocabulario (DESIGN_STATES
   y PLATFORM_STATES). Un candidato tiene el estado de diseño «Candidato» y un
   aceptado no. «Disponible» en Windows CLI exige que el caso de uso tenga
   pruebas automáticas (campo Verificación).
5. Plan de E3 (docs/source/project-management/iteration-plan-e3.md): la tabla
   entre
   <!-- e3-coverage:start --> y <!-- e3-coverage:end --> asigna una sola unidad
   a cada flujo no implementado de cada caso de uso aceptado o candidato, y
   «Básico» a los casos cuyo campo Estado dice «Implementación: ausente» o
   «parcial»; no asigna flujos implementados ni inexistentes. Cada fila tiene
   un estado de planificación (PLANNING_STATES) y su justificación:
   «Planificado» exige una unidad de trabajo de la tabla de dependencias;
   «Futuro» y «Candidato», la unidad «—» y un horizonte H<n> definido en la hoja
   de ruta del producto; «Bloqueado», una decisión D-n pendiente en el registro;
   «No aplicable», la unidad «—» y un motivo. Los flujos propuestos y todos los
   de un candidato tienen el estado «Candidato»; los aprobados de un caso
   aceptado, cualquier otro. La hoja de ruta no es una unidad de trabajo. La
   tabla entre
   <!-- e3-dependencies:start --> y <!-- e3-dependencies:end --> define las
   unidades y sus dependencias, sin ciclos ni unidades desconocidas, y cada
   unidad tiene algún flujo «Planificado». Cada regla de «Reglas aprobadas sin
   implementar» y de «Reglas propuestas», y cada requisito suplementario
   pendiente (sin implementar, parcial, pendiente de medición, divergente,
   condicionado o propuesto) aparece en el plan. Una regla propuesta no está
   también entre las aprobadas y un requisito propuesto no se declara aceptado.
   Es consistencia documental, no evidencia de implementación.
6. Registro de decisiones (docs/source/project-management/governance.md): la
   tabla entre <!-- decision-register:start --> y <!-- decision-register:end -->
   tiene una fila por cada decisión D-n definida en el análisis de requisitos, y
   solo esas, sin repetir, con un estado de DECISION_STATES.
7. Requisitos funcionales (docs/source/requirements/functional-requirements.md):
   el catálogo entre <!-- functional-requirements:start --> y
   <!-- functional-requirements:end --> coincide con los FR derivados de los
   pasos del flujo básico cuyo sujeto es el sistema o un worker (FR-NN.S). Los
   FR citados en la documentación existen. Con --write, se reescribe.
8. Trazabilidad descendente (docs/source/requirements/traceability.md): cada
   caso de uso tiene al menos un requisito de negocio, un proceso y una
   capacidad que lo citan, y la matriz entre <!-- traceability-matrix:start -->
   y <!-- traceability-matrix:end --> coincide con la calculada.

9. Cumplimiento (docs/source/project-management/compliance-matrix.md): cada
   obligación de la tabla entre <!-- compliance-obligations:start --> y
   <!-- compliance-obligations:end --> tiene un identificador I<instrucción>-<sección>
   único y un estado conocido, y la vista por ámbitos entre
   <!-- compliance-scopes:start --> y <!-- compliance-scopes:end --> coincide con
   la derivada de ellas: el estado de un ámbito es el más grave de sus
   obligaciones aplicables (NONCOMPLIANT, PENDING, NOT_VERIFIED, PARTIAL,
   DEFERRED, SATISFIED), o NOT_APPLICABLE si no tiene ninguna. Con --write, la
   vista se reescribe.

Estado de un flujo (alternativo o de excepción): la marca explícita
`[estado: IMPLEMENTACIÓN]`, con los sufijos opcionales `; condicionado` y
`; propuesto` en ese orden, justo después de su título en negrita. IMPLEMENTACIÓN
es implementado, parcial, defecto, divergente, ausente o sin cualificar;
«condicionado» indica que el flujo tiene una condición técnica pendiente;
«propuesto», que es una ampliación pendiente de aprobación del Responsable.
Un flujo sin marca, o con un valor desconocido, es un error: el estado nunca se
deduce del texto libre.

Definición de un caso de uso: la primera palabra de su campo Estado (aceptado,
candidato, retirado...). Un candidato es un objetivo propuesto, documentado y
pendiente de aprobación. Verificación: «prueba en desarrollo» si su campo Verificación
menciona pruebas automáticas; si no, «sin evidencia».

Uso, desde la raíz del repositorio:

    uv run python -m tools.requirements.check_requirements_model            # verificar
    uv run python -m tools.requirements.check_requirements_model --write    # regenerar
    uv run python -m tools.requirements.check_requirements_model --root RUTA

Termina con 0 si todo es coherente y con 1 si no. Rehúsa con 2, sin emitir
veredicto, si no puede medir: falta una entrada canónica (README.md,
docs/source/, el directorio de especificaciones o el modelo de casos de uso) o
no hay ninguna especificación de caso de uso. Una población vacía no es un
modelo coherente, y un fallo del instrumento no es un defecto del modelo.
"""

import argparse
import re
import sys
import unicodedata
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

DOCUMENTATION = Path("docs/source")
THIRD_PARTY_DIRECTORY = Path("docs/source/knowledge-base/references")
USE_CASE_DIRECTORY = Path("docs/source/requirements/use-cases")
USE_CASE_MODEL = Path("docs/source/requirements/use-case-model.md")
BUSINESS_RULES = Path("docs/source/requirements/business-rules.md")
SUPPLEMENTARY = Path("docs/source/requirements/supplementary-specification.md")
ANALYSIS = Path("docs/source/requirements/requirements-analysis.md")
RISK_LIST = Path("docs/source/project-management/risk-list.md")
FUNCTIONAL = Path("docs/source/requirements/functional-requirements.md")
FUNCTIONAL_START = "<!-- functional-requirements:start -->"
FUNCTIONAL_END = "<!-- functional-requirements:end -->"
STEP = re.compile(r"^(\d+)\. (.+)$", re.MULTILINE)
# Un paso del flujo básico deriva FR si su sujeto es el sistema o un worker
# (parte del sistema), al principio o tras una cláusula inicial.
SYSTEM_STEP = re.compile(r"(?:^|[,;] )(?:El|el) (?:sistema|worker)\b")
INLINE_LINK = re.compile(r"\[([^\]]*)\]\([^)]*\)")
TRACEABILITY = Path("docs/source/requirements/traceability.md")
TRACEABILITY_START = "<!-- traceability-matrix:start -->"
TRACEABILITY_END = "<!-- traceability-matrix:end -->"
BUSINESS_REQUIREMENTS = Path("docs/source/requirements/business-requirements.md")
PROCESSES = Path("docs/source/analysis/processes.md")
CAPABILITIES = Path("docs/source/analysis/capabilities.md")
UC_RANGE = re.compile(r"\bUC-(\d{2}) a UC-(\d{2})\b")
MATRIX_START = "<!-- completeness-matrix:start -->"
MATRIX_END = "<!-- completeness-matrix:end -->"
DESIGN = Path("docs/source/architecture/03-target-architecture-and-evolution.md")
REALIZATION_TABLE = "uc-realization"
APPLICABILITY_TABLE = "platform-applicability"
DESIGN_STATES = ("Realizado", "Definido", "Condicionado", "Candidato")
CANDIDATE_DESIGN_STATE = "Candidato"
PLANNED = "Planificado"
CANDIDATE_PLANNING = "Candidato"
BLOCKED = "Bloqueado"
NOT_APPLICABLE = "No aplicable"
PLANNING_STATES = (PLANNED, "Futuro", CANDIDATE_PLANNING, BLOCKED, NOT_APPLICABLE)
NO_UNIT = "—"
ROADMAP = Path("docs/source/product/product-roadmap.md")
HORIZON = re.compile(r"\bH\d+\b")
DECISION = re.compile(r"\bD-\d+\b")
GOVERNANCE = Path("docs/source/project-management/governance.md")
DECISION_TABLE = "decision-register"
DECISION_STATES = ("Aprobada", "Pendiente", "Sustituida")
PLATFORM_STATES = (
    "Disponible",
    "Parcial",
    "Futura",
    "Restringida",
    "No demostrada",
    "No aplicable",
)
PLATFORMS = ("Windows CLI", "Windows GUI", "Android", "iOS")
PLAN = Path("docs/source/project-management/iteration-plan-e3.md")
COVERAGE_TABLE = "e3-coverage"
DEPENDENCY_TABLE = "e3-dependencies"
BASIC_FLOW = "Básico"
PENDING_SUPPLEMENTARY = re.compile(
    r"sin implementar|parcial|pendiente de medición|divergente|condicionado|propuesto",
    re.IGNORECASE,
)

FLOW_STATES = (
    "implementado",
    "parcial",
    "defecto",
    "divergente",
    "ausente",
    "sin cualificar",
)
FLOW_STATE = re.compile(r"^\s*`\[estado: ([a-z ]+?)(; condicionado)?(; propuesto)?\]`")
PROPOSED_RULES = "5. Reglas propuestas"
LINK = re.compile(r"\]\(([^)\s]+)\)")
HEADING = re.compile(r"^#{1,6} (.+)$", re.MULTILINE)
CODE_BLOCK = re.compile(r"```.*?```", re.DOTALL)
FLOW = re.compile(r"^- \*\*([AE]\d+)\.[^\n]*?\*\*(.*)$", re.MULTILINE)
REFERENCES = {
    "UC": re.compile(r"\bUC-(\d{2})\b"),
    "BR": re.compile(r"(?<![A-Z])BR-(\d{2})\b"),
    "SUP": re.compile(r"\bSUP-([A-Z]+\d{2})\b"),
    "D": re.compile(r"(?<![\w-])D-([1-9]\d?)\b"),
    "R": re.compile(r"(?<![A-Z\w-])R-(\d{2})\b"),
    "FR": re.compile(r"\bFR-(\d{2}\.\d+)\b"),
}


@dataclass
class UseCaseCounts:
    """Conteos de un caso de uso para la matriz de completitud."""

    identifier: str
    definition: str
    alternatives: int = 0
    exceptions: int = 0
    states: Counter[str] = field(default_factory=Counter)
    conditioned: int = 0
    proposed: int = 0
    verification: str = "sin evidencia"
    problems: list[str] = field(default_factory=list)
    pending_flows: list[str] = field(default_factory=list)
    proposed_flows: list[str] = field(default_factory=list)
    basic_pending: bool = False
    rules: int = 0
    supplementary: int = 0
    criteria: int = 0
    needs_windows: bool = False


def github_anchor(heading: str) -> str:
    """Ancla que GitHub genera para un encabezado."""
    text = re.sub(r"[`*_]|\[([^\]]*)\]\([^)]*\)", r"\1", heading.strip()).lower()
    kept = "".join(
        character
        for character in text
        if character in " -" or unicodedata.category(character)[0] in "LN"
    )
    return kept.replace(" ", "-")


def anchors_of(text: str) -> set[str]:
    """Anclas de los encabezados, con sufijos para los repetidos."""
    seen: Counter[str] = Counter()
    anchors: set[str] = set()
    for heading in HEADING.findall(CODE_BLOCK.sub("", text)):
        anchor = github_anchor(heading)
        anchors.add(anchor if not seen[anchor] else f"{anchor}-{seen[anchor]}")
        seen[anchor] += 1
    return anchors


def link_problems(root: Path) -> tuple[list[str], list[str]]:
    """Enlaces rotos propios y del material de terceros."""
    documents = [*sorted((root / DOCUMENTATION).rglob("*.md")), root / "README.md"]
    anchors = {
        path.resolve(): anchors_of(path.read_text("utf-8")) for path in documents
    }
    own: list[str] = []
    third_party: list[str] = []
    for path in documents:
        text = CODE_BLOCK.sub("", path.read_text("utf-8"))
        for target in LINK.findall(text):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            target_path, _, fragment = target.partition("#")
            destination = (
                (path.parent / target_path).resolve() if target_path else path.resolve()
            )
            problem = None
            if not destination.exists():
                problem = f"{path.relative_to(root)}: missing {target}"
            elif (
                fragment
                and destination.suffix == ".md"
                and fragment not in anchors.get(destination, set())
            ):
                problem = f"{path.relative_to(root)}: missing anchor {target}"
            if problem:
                relative = path.relative_to(root)
                is_third_party = relative.is_relative_to(THIRD_PARTY_DIRECTORY)
                (third_party if is_third_party else own).append(problem)
    return own, third_party


def defined_identifiers(root: Path) -> dict[str, set[str]]:
    """Identificadores definidos en cada artefacto canónico."""
    model = (root / USE_CASE_MODEL).read_text("utf-8")
    use_cases = {path.name[3:5] for path in (root / USE_CASE_DIRECTORY).glob("uc-*.md")}
    use_cases |= set(re.findall(r"^\| UC-(\d{2}) \|", model, re.MULTILINE))
    rules = (root / BUSINESS_RULES).read_text("utf-8")
    return {
        "UC": use_cases,
        "BR": set(re.findall(r"^\| BR-(\d{2})\b", rules, re.MULTILINE)),
        "SUP": set(
            re.findall(
                r"^\| SUP-([A-Z]+\d{2}) \|",
                (root / SUPPLEMENTARY).read_text("utf-8"),
                re.MULTILINE,
            )
        ),
        "D": set(
            re.findall(
                r"^(?:### |\| )D-(\d{1,2})\b",
                (root / ANALYSIS).read_text("utf-8"),
                re.MULTILINE,
            )
        ),
        "R": set(
            re.findall(
                r"^\| R-(\d{2}) \|", (root / RISK_LIST).read_text("utf-8"), re.MULTILINE
            )
        ),
        "FR": {
            requirement.identifier.removeprefix("FR-")
            for requirement in functional_requirements(root)[0]
        },
    }


RETIRED_RULES = "4. Reglas retiradas"


def without_section(text: str, title: str) -> str:
    """El texto sin la sección `## title` (hasta el siguiente encabezado ##)."""
    kept: list[str] = []
    skipping = False
    for line in text.splitlines():
        if line.startswith("## "):
            skipping = line[3:].strip() == title
        if not skipping:
            kept.append(line)
    return "\n".join(kept)


def duplicate_definition_problems(root: Path) -> list[str]:
    """Identificadores definidos más de una vez en su artefacto canónico.

    Cuenta las especificaciones de casos de uso por número, las filas de BR
    fuera de «Reglas retiradas» (que conserva versiones anteriores con el mismo
    identificador), las filas de SUP y los encabezados «### D-n» del análisis.
    La lista de riesgos y el modelo de casos de uso repiten identificadores en
    varias tablas a propósito y no se miden aquí.
    """
    rules = without_section((root / BUSINESS_RULES).read_text("utf-8"), RETIRED_RULES)
    definitions = {
        USE_CASE_DIRECTORY: [
            f"UC-{path.name[3:5]}"
            for path in (root / USE_CASE_DIRECTORY).glob("uc-*.md")
        ],
        BUSINESS_RULES: re.findall(r"^\| (BR-\d{2})\b", rules, re.MULTILINE),
        SUPPLEMENTARY: re.findall(
            r"^\| (SUP-[A-Z]+\d{2}) \|",
            (root / SUPPLEMENTARY).read_text("utf-8"),
            re.MULTILINE,
        ),
        ANALYSIS: re.findall(
            r"^### (D-\d{1,2})\b", (root / ANALYSIS).read_text("utf-8"), re.MULTILINE
        ),
    }
    return [
        f"{source.as_posix()}: {identifier} defined {count} times"
        for source, identifiers in definitions.items()
        for identifier, count in sorted(Counter(identifiers).items())
        if count > 1
    ]


def identifier_problems(root: Path) -> list[str]:
    """Referencias a identificadores que no están definidos."""
    defined = defined_identifiers(root)
    problems: list[str] = []
    for path in sorted((root / DOCUMENTATION).rglob("*.md")):
        relative = path.relative_to(root)
        if relative.is_relative_to(THIRD_PARTY_DIRECTORY):
            continue
        text = path.read_text("utf-8")
        for kind, pattern in REFERENCES.items():
            for value in sorted(set(pattern.findall(text)) - defined[kind]):
                prefix = "SUP-" if kind == "SUP" else f"{kind}-"
                problems.append(f"{relative}: undefined {prefix}{value}")
    return problems


def section(text: str, title: str) -> str:
    """Contenido de una sección de segundo nivel, sin su encabezado."""
    match = re.search(rf"\n## {re.escape(title)}\n(.*?)(?=\n## |\Z)", text, re.DOTALL)
    return match.group(1) if match else ""


def flow_state(text: str) -> tuple[str, bool, bool] | None:
    """Estado de implementación, condición técnica y propuesta según la marca."""
    match = FLOW_STATE.match(text)
    if match is None or match.group(1) not in FLOW_STATES:
        return None
    return match.group(1), match.group(2) is not None, match.group(3) is not None


def use_case_counts(path: Path) -> UseCaseCounts:
    """Conteos de una especificación de caso de uso."""
    text = path.read_text("utf-8")
    identifier = re.search(r"^# (UC-\d{2})", text, re.MULTILINE)
    status = re.search(r"^- \*\*Estado:\*\* ([^;.\n]+)", text, re.MULTILINE)
    if identifier is None or status is None:
        raise ValueError(f"{path}: missing title or Estado field")
    definition = status.group(1).strip().lower().split()[0]
    counts = UseCaseCounts(identifier=identifier.group(1), definition=definition)
    verification = re.search(r"^- \*\*Verificación:\*\* ([^\n]+)", text, re.MULTILINE)
    if verification and "pruebas automáticas" in verification.group(1):
        counts.verification = "prueba en desarrollo"
    flows = FLOW.findall(section(text, "Flujos alternativos")) + FLOW.findall(
        section(text, "Excepciones")
    )
    counts.alternatives = sum(1 for flow, _ in flows if flow.startswith("A"))
    counts.exceptions = sum(1 for flow, _ in flows if flow.startswith("E"))
    for flow, body in flows:
        state = flow_state(body)
        if state is None:
            counts.problems.append(
                f"{path.name}: {flow} has no valid [estado: ...] mark"
            )
            continue
        counts.states[state[0]] += 1
        counts.conditioned += state[1]
        counts.proposed += state[2]
        if state[0] != "implementado":
            if state[2]:
                counts.proposed_flows.append(flow)
            else:
                counts.pending_flows.append(flow)
    status_line = re.search(r"^- \*\*Estado:\*\* ([^\n]+)", text, re.MULTILINE)
    counts.basic_pending = bool(
        status_line
        and re.search(r"Implementación: (ausente|parcial)", status_line.group(1))
    )
    counts.rules = len(set(REFERENCES["BR"].findall(text)))
    counts.supplementary = len(set(REFERENCES["SUP"].findall(text)))
    counts.criteria = len(
        re.findall(r"^\d+\. ", section(text, "Criterios de aceptación"), re.MULTILINE)
    )
    counts.needs_windows = "**Windows**" in text
    return counts


def use_case_rows(root: Path) -> list[UseCaseCounts]:
    """Conteos de todas las especificaciones de casos de uso."""
    return [
        use_case_counts(path)
        for path in sorted((root / USE_CASE_DIRECTORY).glob("uc-*.md"))
    ]


def completeness_matrix(root: Path) -> str:
    """Tabla Markdown de la matriz de completitud."""
    rows = use_case_rows(root)
    header = (
        "| UC | Definición | Alternativos | Excepciones | "
        + " | ".join(state.capitalize() for state in FLOW_STATES)
        + " | Condicionados | Propuestos | Reglas | Suplementarios | Criterios"
        + " | Verificación"
        + " | Necesita Windows |"
    )
    separator = "|" + "---|" * (11 + len(FLOW_STATES))
    lines = [header, separator]
    for row in rows:
        cells = [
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
        ]
        lines.append("| " + " | ".join(cells) + " |")
    totals = [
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
    ]
    lines.append("| " + " | ".join(totals) + " |")
    return "\n".join(lines)


def generated_section_problems(
    root: Path, relative: Path, markers: tuple[str, str], expected: str, *, write: bool
) -> list[str]:
    """Diferencias entre una sección generada publicada y la calculada."""
    path = root / relative
    text = path.read_text("utf-8")
    start, end = markers
    if start not in text or end not in text:
        return [f"{relative}: missing {start.split()[1].split(':')[0]} markers"]
    before, rest = text.split(start, 1)
    published, after = rest.split(end, 1)
    if published.strip() == expected:
        return []
    if write:
        path.write_text(f"{before}{start}\n{expected}\n{end}{after}", "utf-8")
        return []
    name = start.split()[1].split(":")[0]
    return [f"{relative}: {name} is out of date (run with --write)"]


def matrix_problems(root: Path, *, write: bool) -> list[str]:
    """Diferencias entre la matriz publicada y la calculada."""
    return generated_section_problems(
        root,
        USE_CASE_MODEL,
        (MATRIX_START, MATRIX_END),
        completeness_matrix(root),
        write=write,
    )


@dataclass(frozen=True, slots=True)
class FunctionalRequirement:
    """FR derivado de un paso del flujo básico en el que actúa el sistema."""

    identifier: str
    use_case: str
    step: int
    capability: str
    definition: str
    basic_pending: bool


def functional_requirements(root: Path) -> tuple[list[FunctionalRequirement], int]:
    """FR derivados de los flujos básicos y número total de pasos básicos."""
    requirements: list[FunctionalRequirement] = []
    steps = 0
    for path in sorted((root / USE_CASE_DIRECTORY).glob("uc-*.md")):
        counts = use_case_counts(path)
        basic_flow = section(path.read_text("utf-8"), "Flujo básico")
        for number, step in STEP.findall(basic_flow):
            steps += 1
            if not SYSTEM_STEP.search(step):
                continue
            requirements.append(
                FunctionalRequirement(
                    identifier=f"FR-{counts.identifier[3:]}.{number}",
                    use_case=counts.identifier,
                    step=int(number),
                    capability=INLINE_LINK.sub(r"\1", step.strip()),
                    definition=counts.definition,
                    basic_pending=counts.basic_pending,
                )
            )
    return requirements, steps


def functional_requirements_catalog(root: Path) -> str:
    """Tabla Markdown del catálogo de FR."""
    requirements, steps = functional_requirements(root)
    use_cases = {requirement.use_case for requirement in requirements}
    lines = [
        f"Pasos de flujos básicos: **{steps}**. FR derivados (pasos con el "
        f"sistema como sujeto): **{len(requirements)}**, de **{len(use_cases)}** "
        "casos de uso.",
        "",
        "| FR | Origen | Capacidad (paso del sistema) | Definición del UC "
        "| Flujo básico |",
        "|---|---|---|---|---|",
    ]
    for requirement in requirements:
        capability = requirement.capability.replace("|", "\\|")
        state = "pendiente" if requirement.basic_pending else "implementado"
        lines.append(
            f"| {requirement.identifier} | {requirement.use_case} paso "
            f"{requirement.step} | {capability} | {requirement.definition} "
            f"| {state} |"
        )
    return "\n".join(lines)


def use_cases_in(text: str) -> set[str]:
    """Casos de uso citados en un texto, con los rangos «UC-NN a UC-MM»."""
    cited = set(REFERENCES["UC"].findall(text))
    for first, last in UC_RANGE.findall(text):
        cited |= {f"{number:02d}" for number in range(int(first), int(last) + 1)}
    return {f"UC-{number}" for number in cited}


def relation_rows(root: Path, relative: Path, prefix: str) -> dict[str, set[str]]:
    """Casos de uso de cada fila `| <prefijo>… |` de una tabla de relaciones."""
    path = root / relative
    if not path.is_file():
        return {}
    rows: dict[str, set[str]] = {}
    pattern = rf"^\| ({re.escape(prefix)}\d+) \|(.*)$"
    for identifier, rest in re.findall(pattern, path.read_text("utf-8"), re.M):
        rows[identifier] = use_cases_in(rest)
    return rows


def related(rows: dict[str, set[str]], use_case: str) -> list[str]:
    """Identificadores de las filas que citan un caso de uso."""
    return sorted(identifier for identifier, cited in rows.items() if use_case in cited)


@dataclass(frozen=True, slots=True)
class TraceabilityRow:
    """Relaciones descendentes de un caso de uso."""

    use_case: UseCaseCounts
    business: list[str]
    processes: list[str]
    capabilities: list[str]


def traceability_rows(root: Path) -> list[TraceabilityRow]:
    """Por caso de uso: sus conteos, BReq, procesos y capacidades relacionados."""
    business = relation_rows(root, BUSINESS_REQUIREMENTS, "BReq-")
    processes = relation_rows(root, PROCESSES, "P")
    capabilities = relation_rows(root, CAPABILITIES, "C")
    return [
        TraceabilityRow(
            use_case=row,
            business=related(business, row.identifier),
            processes=related(processes, row.identifier),
            capabilities=related(capabilities, row.identifier),
        )
        for row in use_case_rows(root)
    ]


def traceability_matrix(root: Path) -> str:
    """Tabla Markdown de la matriz descendente por caso de uso."""
    requirements, _ = functional_requirements(root)
    fr_counts = Counter(requirement.use_case for requirement in requirements)
    lines = [
        "| UC | Definición | BReq | Procesos | Capacidades | Alternativos "
        "| Excepciones | FR | Criterios | Flujo básico | Verificación |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for trace in traceability_rows(root):
        row = trace.use_case
        cells = [
            row.identifier,
            row.definition,
            ", ".join(trace.business) or "—",
            ", ".join(trace.processes) or "—",
            ", ".join(trace.capabilities) or "—",
            str(row.alternatives),
            str(row.exceptions),
            str(fr_counts[row.identifier]),
            str(row.criteria),
            "pendiente" if row.basic_pending else "implementado",
            row.verification,
        ]
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def traceability_problems(root: Path, *, write: bool) -> list[str]:
    """Casos de uso sin relación descendente y matriz desactualizada."""
    if not (root / TRACEABILITY).is_file():
        return []
    problems = [
        f"{trace.use_case.identifier} has no {name}"
        for trace in traceability_rows(root)
        for name, values in (
            ("business requirement", trace.business),
            ("process", trace.processes),
            ("capability", trace.capabilities),
        )
        if not values
    ]
    return problems + generated_section_problems(
        root,
        TRACEABILITY,
        (TRACEABILITY_START, TRACEABILITY_END),
        traceability_matrix(root),
        write=write,
    )


def functional_problems(root: Path, *, write: bool) -> list[str]:
    """Diferencias entre el catálogo de FR publicado y el calculado."""
    return generated_section_problems(
        root,
        FUNCTIONAL,
        (FUNCTIONAL_START, FUNCTIONAL_END),
        functional_requirements_catalog(root),
        write=write,
    )


def marked_table_rows(text: str, name: str) -> list[list[str]] | None:
    """Celdas de las filas de casos de uso de una tabla entre marcadores."""
    start, end = f"<!-- {name}:start -->", f"<!-- {name}:end -->"
    if start not in text or end not in text:
        return None
    table = text.split(start, 1)[1].split(end, 1)[0]
    return [
        [cell.strip() for cell in line.strip().strip("|").split("|")]
        for line in table.splitlines()
        if line.startswith("| UC-")
    ]


def coverage_problems(
    name: str, rows: list[list[str]], accepted: set[str]
) -> list[str]:
    """Casos de uso aceptados o candidatos ausentes, repetidos o desconocidos."""
    found = Counter(row[0] for row in rows)
    problems = [
        f"{DESIGN}: {name} lacks {identifier}"
        for identifier in sorted(accepted - set(found))
    ]
    problems += [
        f"{DESIGN}: {name} repeats {identifier}"
        for identifier, count in sorted(found.items())
        if count > 1
    ]
    problems += [
        f"{DESIGN}: {name} has {identifier}, which is not an accepted or candidate"
        " use case"
        for identifier in sorted(set(found) - accepted)
    ]
    return problems


def design_problems(root: Path) -> list[str]:
    """Cobertura y estados de la realización y de la aplicabilidad por plataforma."""
    design_path = root / DESIGN
    if not design_path.exists():
        return [f"{DESIGN}: missing"]
    text = design_path.read_text("utf-8")
    use_cases = {row.identifier: row for row in use_case_rows(root)}
    candidates = {
        identifier
        for identifier, row in use_cases.items()
        if row.definition == "candidato"
    }
    accepted = {
        identifier
        for identifier, row in use_cases.items()
        if row.definition == "aceptado"
    }
    problems: list[str] = []
    realization = marked_table_rows(text, REALIZATION_TABLE)
    if realization is None:
        problems.append(f"{DESIGN}: missing {REALIZATION_TABLE} markers")
    else:
        problems += coverage_problems(
            REALIZATION_TABLE, realization, accepted | candidates
        )
        problems += [
            f"{DESIGN}: {row[0]} has unknown design state {row[-1]!r}"
            for row in realization
            if row[-1] not in DESIGN_STATES
        ]
        problems += [
            f"{DESIGN}: {row[0]} must be {CANDIDATE_DESIGN_STATE!r} only if it is"
            " a candidate"
            for row in realization
            if (row[0] in candidates) != (row[-1] == CANDIDATE_DESIGN_STATE)
        ]
    applicability = marked_table_rows(text, APPLICABILITY_TABLE)
    if applicability is None:
        problems.append(f"{DESIGN}: missing {APPLICABILITY_TABLE} markers")
        return problems
    problems += coverage_problems(
        APPLICABILITY_TABLE, applicability, accepted | candidates
    )
    for row in applicability:
        for platform, state in zip(
            PLATFORMS, row[1 : 1 + len(PLATFORMS)], strict=False
        ):
            if state not in PLATFORM_STATES:
                problems.append(
                    f"{DESIGN}: {row[0]} has unknown {platform} state {state!r}"
                )
        use_case = use_cases.get(row[0])
        if (
            row[1] == "Disponible"
            and use_case is not None
            and use_case.verification == "sin evidencia"
        ):
            problems.append(
                f"{DESIGN}: {row[0]} is Disponible on Windows CLI"
                " without automated tests"
            )
    return problems


def marked_rows(text: str, name: str) -> list[list[str]] | None:
    """Celdas de las filas de datos de una tabla entre marcadores."""
    start, end = f"<!-- {name}:start -->", f"<!-- {name}:end -->"
    if start not in text or end not in text:
        return None
    table = text.split(start, 1)[1].split(end, 1)[0]
    rows = [
        [cell.strip() for cell in line.strip().strip("|").split("|")]
        for line in table.splitlines()
        if line.startswith("|")
    ]
    return [row for row in rows[2:] if row]


COMPLIANCE = Path("docs/source/project-management/compliance-matrix.md")
OBLIGATION_TABLE = "compliance-obligations"
SCOPES_START = "<!-- compliance-scopes:start -->"
SCOPES_END = "<!-- compliance-scopes:end -->"
OBLIGATION_ID = re.compile(r"^I\d{3}-\d{2,3}[a-z]?$")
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


def consolidated_state(states: list[str]) -> str:
    """Estado de un ámbito derivado de los estados de sus obligaciones."""
    applicable = [state for state in states if state != NOT_APPLICABLE_STATE]
    if not applicable:
        return NOT_APPLICABLE_STATE
    return min(applicable, key=COMPLIANCE_STATES.index)


def compliance_scopes(rows: list[list[str]]) -> str:
    """Vista por ámbitos calculada a partir de las obligaciones individuales."""
    scopes: dict[str, list[str]] = {}
    for row in rows:
        scopes.setdefault(row[4], []).append(row[5].strip("`"))
    lines = [
        "| Ámbito | Obligaciones | Aplicables | `SATISFIED` | `PARTIAL` "
        "| `NONCOMPLIANT` | Otras | Estado consolidado |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for scope, states in scopes.items():
        counts = Counter(states)
        applicable = len(states) - counts[NOT_APPLICABLE_STATE]
        others = applicable - counts["SATISFIED"] - counts["PARTIAL"]
        others -= counts["NONCOMPLIANT"]
        lines.append(
            f"| {scope} | {len(states)} | {applicable} | {counts['SATISFIED']} "
            f"| {counts['PARTIAL']} | {counts['NONCOMPLIANT']} | {others} "
            f"| `{consolidated_state(states)}` |"
        )
    return "\n".join(lines)


def obligation_row_problems(name: str, rows: list[list[str]]) -> list[str]:
    """Filas de obligaciones con columnas, identificador o estado inválidos."""
    problems: list[str] = []
    known = {*COMPLIANCE_STATES, NOT_APPLICABLE_STATE}
    for row in rows:
        if len(row) != 8:
            problems.append(f"{name}: {row[0]} has {len(row)} columns")
            continue
        if not OBLIGATION_ID.match(row[0]):
            problems.append(f"{name}: invalid obligation id {row[0]!r}")
        if row[5].strip("`") not in known:
            problems.append(f"{name}: {row[0]} has unknown state {row[5]!r}")
    problems.extend(
        f"{name}: {identifier} is listed {count} times"
        for identifier, count in sorted(Counter(row[0] for row in rows).items())
        if count > 1
    )
    return problems


def compliance_problems(root: Path, *, write: bool) -> list[str]:
    """Obligaciones válidas y vista por ámbitos coincidente con ellas."""
    name = COMPLIANCE.as_posix()
    path = root / COMPLIANCE
    if not path.exists():
        return [f"{name}: missing"]
    rows = marked_rows(path.read_text("utf-8"), OBLIGATION_TABLE)
    if rows is None:
        return [f"{name}: missing {OBLIGATION_TABLE} markers"]
    if not rows:
        return [f"{name}: {OBLIGATION_TABLE} has no obligation"]
    problems = obligation_row_problems(name, rows)
    if problems:
        return problems
    return generated_section_problems(
        root,
        COMPLIANCE,
        (SCOPES_START, SCOPES_END),
        compliance_scopes(rows),
        write=write,
    )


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


def pending_identifiers(root: Path) -> tuple[set[str], set[str]]:
    """Reglas aprobadas sin implementar o propuestas y suplementarios pendientes."""
    rules_document = (root / BUSINESS_RULES).read_text("utf-8")
    rules = set()
    for title in ("2. Reglas aprobadas sin implementar", PROPOSED_RULES):
        rules |= set(
            re.findall(
                r"^\| (BR-\d{2}) \|", section(rules_document, title), re.MULTILINE
            )
        )
    supplementary = {
        match.group(1)
        for match in re.finditer(
            r"^\| (SUP-[A-Z]+\d{2}) \| ([^|]*)\|",
            (root / SUPPLEMENTARY).read_text("utf-8"),
            re.MULTILINE,
        )
        if PENDING_SUPPLEMENTARY.search(match.group(2))
    }
    return rules, supplementary


def dependency_problems(
    dependencies: list[list[str]],
) -> tuple[dict[str, set[str]], list[str]]:
    """Unidades del plan, dependencias hacia unidades desconocidas y ciclos."""
    edges: dict[str, set[str]] = {}
    for row in dependencies:
        edges.setdefault(row[0], set())
        if row[1] != "—":
            edges[row[0]].update(unit.strip() for unit in row[1].split(","))
    problems = [
        f"{PLAN}: {unit} depends on unknown unit {target}"
        for unit, targets in sorted(edges.items())
        for target in sorted(targets)
        if target not in edges
    ]
    if has_cycle(edges):
        problems.append(f"{PLAN}: the unit dependencies have a cycle")
    return edges, problems


def planning_context(root: Path) -> tuple[set[str], set[str]]:
    """Horizontes de la hoja de ruta y decisiones pendientes del registro."""
    roadmap = root / ROADMAP
    horizons = (
        set(re.findall(r"^\| (H\d+)\.", roadmap.read_text("utf-8"), re.MULTILINE))
        if roadmap.exists()
        else set()
    )
    governance = root / GOVERNANCE
    rows = (
        marked_rows(governance.read_text("utf-8"), DECISION_TABLE)
        if governance.exists()
        else None
    )
    pending = {row[0] for row in rows or [] if row[-1] == "Pendiente"}
    return horizons, pending


def planning_row_problems(
    row: list[str], units: set[str], horizons: set[str], pending: set[str]
) -> list[str]:
    """Estado de planificación de una fila coherente con su unidad y su motivo."""
    identifier, _flows, unit, *rest = row
    state = rest[0] if rest else ""
    reason = rest[1] if len(rest) > 1 else ""
    prefix = f"{PLAN}: {identifier}"
    if state not in PLANNING_STATES:
        return [f"{prefix} has unknown planning state {state!r}"]
    if state == PLANNED:
        return (
            [] if unit in units else [f"{prefix} is {PLANNED} with unknown unit {unit}"]
        )
    if state == BLOCKED:
        blocking = set(DECISION.findall(reason))
        problems = (
            [] if unit in units | {NO_UNIT} else [f"{prefix} uses unknown unit {unit}"]
        )
        if not blocking & pending:
            problems.append(f"{prefix} is {BLOCKED} without a pending decision")
        return problems
    problems = [] if unit == NO_UNIT else [f"{prefix} is {state} but names unit {unit}"]
    if state == NOT_APPLICABLE:
        if reason in ("", NO_UNIT):
            problems.append(f"{prefix} is {NOT_APPLICABLE} without a reason")
    elif not set(HORIZON.findall(reason)) & horizons:
        problems.append(f"{prefix} is {state} without a roadmap horizon")
    return problems


def flow_coverage_problems(
    root: Path, coverage: list[list[str]], units: set[str]
) -> list[str]:
    """Cada flujo pendiente con una fila y un estado de planificación coherente."""
    horizons, pending = planning_context(root)
    problems: list[str] = []
    assigned: dict[str, Counter[str]] = {}
    states: dict[tuple[str, str], str] = {}
    for row in coverage:
        identifier, flows = row[0], row[1]
        problems += planning_row_problems(row, units, horizons, pending)
        names = [flow.strip() for flow in flows.split(",")]
        assigned.setdefault(identifier, Counter()).update(names)
        state = row[3] if len(row) > 3 else ""
        states.update({(identifier, name): state for name in names})
    for use_case in use_case_rows(root):
        if use_case.definition in ("aceptado", "candidato"):
            problems += use_case_coverage_problems(
                use_case, assigned.get(use_case.identifier, Counter())
            )
            problems += candidate_planning_problems(use_case, states)
    planned_units = {row[2] for row in coverage if len(row) > 3 and row[3] == PLANNED}
    problems += [
        f"{PLAN}: {unit} has no {PLANNED} flow"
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
    use_case: UseCaseCounts, states: dict[tuple[str, str], str]
) -> list[str]:
    """Propuestas con un estado distinto de Candidato y aprobados como Candidato."""
    pending_approval = candidate_flows(use_case)
    problems = []
    for (identifier, flow), state in sorted(states.items()):
        if identifier != use_case.identifier or state not in PLANNING_STATES:
            continue
        if flow in pending_approval and state != CANDIDATE_PLANNING:
            problems.append(
                f"{PLAN}: {identifier} {flow} awaits approval and must be"
                f" {CANDIDATE_PLANNING}"
            )
        elif flow not in pending_approval and state == CANDIDATE_PLANNING:
            problems.append(
                f"{PLAN}: {identifier} {flow} is approved and cannot be"
                f" {CANDIDATE_PLANNING}"
            )
    return problems


def use_case_coverage_problems(
    use_case: UseCaseCounts, found: Counter[str]
) -> list[str]:
    """Flujos pendientes sin unidad, repetidos o que no están pendientes."""
    expected = set(use_case.pending_flows) | set(use_case.proposed_flows)
    if use_case.basic_pending:
        expected.add(BASIC_FLOW)
    identifier = use_case.identifier
    return [
        *(
            f"{PLAN}: {identifier} {flow} has no unit"
            for flow in sorted(expected - set(found))
        ),
        *(
            f"{PLAN}: {identifier} {flow} is assigned twice"
            for flow, count in sorted(found.items())
            if count > 1
        ),
        *(
            f"{PLAN}: {identifier} {flow} is implemented or does not exist"
            for flow in sorted(set(found) - expected)
        ),
    ]


def plan_problems(root: Path) -> list[str]:
    """Cobertura de los flujos, grafo de unidades y requisitos del plan de E3."""
    plan_path = root / PLAN
    if not plan_path.exists():
        return [f"{PLAN}: missing"]
    text = plan_path.read_text("utf-8")
    dependencies = marked_rows(text, DEPENDENCY_TABLE)
    coverage = marked_rows(text, COVERAGE_TABLE)
    if dependencies is None or coverage is None:
        return [f"{PLAN}: missing {DEPENDENCY_TABLE} or {COVERAGE_TABLE} markers"]
    edges, problems = dependency_problems(dependencies)
    problems += flow_coverage_problems(root, coverage, set(edges))
    rules, supplementary = pending_identifiers(root)
    mentioned = set(re.findall(r"\b(?:BR|SUP)-[A-Z]*\d{2}\b", text))
    problems += [
        f"{PLAN}: {identifier} has no strategy in the plan"
        for identifier in sorted((rules | supplementary) - mentioned)
    ]
    return problems + proposal_problems(root)


def proposal_problems(root: Path) -> list[str]:
    """Propuestas mezcladas con requisitos aprobados."""
    rules_document = (root / BUSINESS_RULES).read_text("utf-8")
    approved = set(
        re.findall(
            r"^\| (BR-\d{2}) \|",
            section(rules_document, "2. Reglas aprobadas sin implementar")
            + section(rules_document, "1. Reglas vigentes"),
            re.MULTILINE,
        )
    )
    proposed = set(
        re.findall(
            r"^\| (BR-\d{2}) \|", section(rules_document, PROPOSED_RULES), re.MULTILINE
        )
    )
    problems = [
        f"{BUSINESS_RULES}: {rule} is both proposed and approved"
        for rule in sorted(approved & proposed)
    ]
    for match in re.finditer(
        r"^\| (SUP-[A-Z]+\d{2}) \| ([^|]*)\|",
        (root / SUPPLEMENTARY).read_text("utf-8"),
        re.MULTILINE,
    ):
        status = match.group(2)
        if re.search(r"propuesto", status, re.IGNORECASE) and re.search(
            r"\baceptado\b", status, re.IGNORECASE
        ):
            problems.append(
                f"{SUPPLEMENTARY}: {match.group(1)} is both proposed and accepted"
            )
    return problems


def decision_problems(root: Path) -> list[str]:
    """Registro de decisiones completo, sin repeticiones y con estados conocidos."""
    path = root / GOVERNANCE
    if not path.exists():
        return [f"{GOVERNANCE}: missing"]
    rows = marked_rows(path.read_text("utf-8"), DECISION_TABLE)
    if rows is None:
        return [f"{GOVERNANCE}: missing {DECISION_TABLE} markers"]
    found = Counter(row[0] for row in rows)
    defined = {f"D-{value}" for value in defined_identifiers(root)["D"]}
    return [
        *(
            f"{GOVERNANCE}: {name} is not registered"
            for name in sorted(defined - set(found))
        ),
        *(
            f"{GOVERNANCE}: {name} is not a defined decision"
            for name in sorted(set(found) - defined)
        ),
        *(
            f"{GOVERNANCE}: {name} is registered twice"
            for name, count in sorted(found.items())
            if count > 1
        ),
        *(
            f"{GOVERNANCE}: {row[0]} has unknown state {row[-1]!r}"
            for row in rows
            if row[-1] not in DECISION_STATES
        ),
    ]


REFUSED = 2
REQUIRED_INPUTS = (Path("README.md"), DOCUMENTATION, USE_CASE_DIRECTORY, USE_CASE_MODEL)


def refusal_reasons(root: Path) -> list[str]:
    """Motivos por los que no se puede emitir un veredicto sobre `root`."""
    reasons = [
        f"{relative.as_posix()}: canonical input missing"
        for relative in REQUIRED_INPUTS
        if not (root / relative).exists()
    ]
    use_cases = root / USE_CASE_DIRECTORY
    if use_cases.is_dir() and not any(use_cases.glob("uc-*.md")):
        reasons.append(
            f"{USE_CASE_DIRECTORY.as_posix()}: no use case specification "
            "(empty population)"
        )
    return reasons


def main() -> int:
    """Ejecuta las verificaciones: 0 coherente, 1 incoherente, 2 sin veredicto."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument(
        "--write", action="store_true", help="regenerate the generated sections"
    )
    arguments = parser.parse_args()
    root = arguments.root.resolve()
    reasons = refusal_reasons(root)
    if reasons:
        for reason in reasons:
            print(reason)
        print("requirements model: REFUSED (no verdict emitted)")
        return REFUSED
    own_links, third_party_links = link_problems(root)
    problems = [
        *(problem for row in use_case_rows(root) for problem in row.problems),
        *own_links,
        *identifier_problems(root),
        *duplicate_definition_problems(root),
        *matrix_problems(root, write=arguments.write),
        *functional_problems(root, write=arguments.write),
        *traceability_problems(root, write=arguments.write),
        *design_problems(root),
        *plan_problems(root),
        *decision_problems(root),
        *compliance_problems(root, write=arguments.write),
    ]
    for problem in problems:
        print(problem)
    print(
        f"links: {len(own_links)} broken; "
        f"third-party (not modified, not failing): {len(third_party_links)}"
    )
    print(
        "requirements model: " + ("OK" if not problems else f"{len(problems)} problems")
    )
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
