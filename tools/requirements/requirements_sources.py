r"""Extracción de los artefactos del modelo de requisitos desde la documentación.

Es la biblioteca del modelo de requisitos que el inventario de mecanismos
(§6 y §11) ponía como condición para separar las comprobaciones del
verificador: interpreta los artefactos canónicos a partir de la estructura
común de un documento (`tools/documentation/document_structure.py`), sea su
formato Markdown o reStructuredText, y produce la representación que ya usaban
los verificadores (`UseCaseCounts`, `FunctionalRequirement`, conjuntos de
identificadores, filas de relaciones y de tablas entre marcas). No es un
modelo del producto: solo lo que las comprobaciones necesitan.

Qué lee y de dónde (rutas sin sufijo, relativas a la raíz documental):

- UC: especificaciones `requirements/use-cases/uc-NN-*` (título `UC-NN`,
  campos Estado y Verificación) y filas `UC-NN` del modelo de casos de uso.
- Pasos del flujo básico: lista numerada de la sección «Flujo básico».
- Flujos alternativos y de excepción: viñetas de «Flujos alternativos» y
  «Excepciones» que empiezan por la negrita `AN.`/`EN.`, seguida del literal
  `[estado: …]`.
- Criterios: lista numerada de «Criterios de aceptación». Necesita Windows:
  una negrita «Windows» en la especificación.
- BR (`requirements/business-rules`): filas cuya primera celda empieza por
  `BR-NN`, con la sección que las contiene.
- SUP (`requirements/supplementary-specification`): filas `SUP-XNN` con su
  estado en la segunda celda.
- D (`requirements/requirements-analysis`): encabezados de tercer nivel `D-N.`
  y filas `D-N`. R (`project-management/risk-list`): filas `R-NN`.
- BReq, procesos y capacidades (`requirements/business-requirements`,
  `analysis/processes`, `analysis/capabilities`): filas `BReq-N`, `PN`, `CN` y
  los UC citados en el resto de la fila. Horizontes (`product/product-roadmap`):
  filas `HN.`.
- Tablas entre marcas del diseño, del plan de E3 y del registro de decisiones.
- Referencias a identificadores: expresiones de identificador sobre el texto
  de todos los documentos (son símbolos, iguales en los dos formatos).

Uso como instrumento de preservación (comparar la representación de dos
raíces documentales, por ejemplo antes y después de convertir un documento):

    uv run python -m tools.requirements.requirements_sources \
        --root A --documentation-root docs/source \
        --compare-root B --compare-documentation-root doc

Termina con 0 si las dos representaciones son equivalentes, con 1 si difieren
(imprime cada diferencia) y con 2 si alguna no se puede leer.
"""

import argparse
import json
import re
import sys
from collections import Counter
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from tools.documentation.document_structure import (
    LITERAL,
    STRONG,
    DocumentStructure,
    Inline,
    InterpretationError,
    render_markdown,
)
from tools.documentation.layout import DOCUMENTATION_ROOT, THIRD_PARTY_MATERIAL
from tools.documentation.source_documents import (
    UnresolvedSourceError,
    all_documents,
    population,
    read_document,
    resolve,
)

USE_CASE_DIRECTORY = Path("requirements/use-cases")
USE_CASE_MODEL = Path("requirements/use-case-model")
BUSINESS_RULES = Path("requirements/business-rules")
SUPPLEMENTARY = Path("requirements/supplementary-specification")
ANALYSIS = Path("requirements/requirements-analysis")
RISK_LIST = Path("project-management/risk-list")
FUNCTIONAL = Path("requirements/functional-requirements")
TRACEABILITY = Path("requirements/traceability")
BUSINESS_REQUIREMENTS = Path("requirements/business-requirements")
PROCESSES = Path("analysis/processes")
CAPABILITIES = Path("analysis/capabilities")
DESIGN = Path("architecture/03-target-architecture-and-evolution")
ROADMAP = Path("product/product-roadmap")
GOVERNANCE = Path("project-management/governance")
PLAN = Path("project-management/iteration-plan-e3")
# Catálogos sin los que no se puede medir nada: si faltan, no hay veredicto.
CATALOGS = (BUSINESS_RULES, SUPPLEMENTARY, ANALYSIS, RISK_LIST)

BASIC_FLOW_SECTION = "Flujo básico"
FLOW_SECTIONS = ("Flujos alternativos", "Excepciones")
CRITERIA_SECTION = "Criterios de aceptación"
CURRENT_RULES = "1. Reglas vigentes"
APPROVED_PENDING_RULES = "2. Reglas aprobadas sin implementar"
RETIRED_RULES = "4. Reglas retiradas"
PROPOSED_RULES = "5. Reglas propuestas"

FLOW_STATES = (
    "implementado",
    "parcial",
    "defecto",
    "divergente",
    "ausente",
    "sin cualificar",
)
FLOW_STATE = re.compile(r"^\[estado: ([a-z ]+?)(; condicionado)?(; propuesto)?\]$")
FLOW_IDENTIFIER = re.compile(r"^([AE]\d+)\.")
USE_CASE_TITLE = re.compile(r"^(UC-\d{2})")
STATUS_HEAD = re.compile(r"[^;.]+")
SYSTEM_STEP = re.compile(r"(?:^|[,;] )(?:El|el) (?:sistema|worker)\b")
UC_RANGE = re.compile(r"\bUC-(\d{2}) a UC-(\d{2})\b")
PENDING_SUPPLEMENTARY = re.compile(
    r"sin implementar|parcial|pendiente de medición|divergente|condicionado|propuesto",
    re.IGNORECASE,
)
REFERENCES = {
    "UC": re.compile(r"\bUC-(\d{2})\b"),
    "BR": re.compile(r"(?<![A-Z])BR-(\d{2})\b"),
    "SUP": re.compile(r"\bSUP-([A-Z]+\d{2})\b"),
    "D": re.compile(r"(?<![\w-])D-([1-9]\d?)\b"),
    "R": re.compile(r"(?<![A-Z\w-])R-(\d{2})\b"),
    "FR": re.compile(r"\bFR-(\d{2}\.\d+)\b"),
}


SUFFIX = re.compile(r"\.(?:md|rst)\b")


class MissingSourceError(Exception):
    """Falta un documento canónico sin el que no se puede medir."""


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
    steps: list[tuple[int, Inline]] = field(default_factory=list)
    flows: list[tuple[str, str | None]] = field(default_factory=list)
    provenance: str = ""


@dataclass(frozen=True, slots=True)
class FunctionalRequirement:
    """FR derivado de un paso del flujo básico en el que actúa el sistema."""

    identifier: str
    use_case: str
    step: int
    capability: Inline
    definition: str
    basic_pending: bool


class Sources:
    """Documentos canónicos de una raíz documental, leídos una vez."""

    def __init__(self, root: Path, documentation: Path = DOCUMENTATION_ROOT) -> None:
        """Raíz del repositorio y raíz documental relativa a ella."""
        self.root = root.resolve()
        self.documentation = documentation
        self.base = self.root / documentation
        self._use_cases: tuple[list[UseCaseCounts], list[str]] | None = None

    def relative(self, path: Path) -> str:
        """Ruta de un documento relativa a la raíz del repositorio."""
        return path.resolve().relative_to(self.root).as_posix()

    def display(self, stem: Path) -> str:
        """Ruta con la que se cita un artefacto: la real o, si falta, en Markdown."""
        path = resolve(self.base, stem)
        if path is not None:
            return self.relative(path)
        return f"{(self.documentation / stem).as_posix()}.md"

    def path(self, stem: Path) -> Path | None:
        """Documento de un artefacto, o None si no existe."""
        return resolve(self.base, stem)

    def document(self, stem: Path) -> DocumentStructure | None:
        """Estructura de un artefacto, o None si no existe."""
        path = self.path(stem)
        return read_document(path) if path is not None else None

    def require(self, stem: Path) -> DocumentStructure:
        """Estructura de un artefacto que tiene que existir."""
        document = self.document(stem)
        if document is None:
            raise MissingSourceError(f"{self.display(stem)}: canonical input missing")
        return document

    def use_case_paths(self) -> list[Path]:
        """Especificaciones de casos de uso, en los dos formatos."""
        return population(self.base / USE_CASE_DIRECTORY, "uc-*")

    def documents(self) -> list[Path]:
        """Documentos propios de la raíz documental, sin material de terceros."""
        third_party = self.base / THIRD_PARTY_MATERIAL
        return [
            path
            for path in all_documents(self.base)
            if not path.is_relative_to(third_party)
        ]

    def use_cases(self) -> tuple[list[UseCaseCounts], list[str]]:
        """Casos de uso interpretados y problemas de las especificaciones."""
        if self._use_cases is None:
            rows: list[UseCaseCounts] = []
            problems: list[str] = []
            for path in self.use_case_paths():
                try:
                    rows.append(use_case_counts(read_document(path), self))
                except SpecificationError as error:
                    problems.append(str(error))
            self._use_cases = rows, problems
        return self._use_cases


class SpecificationError(Exception):
    """Una especificación de caso de uso no tiene sus campos obligatorios."""


def rows_where(
    document: DocumentStructure,
    predicate: Callable[[tuple[Inline, ...]], bool],
    *,
    sections: tuple[str, ...] | None = None,
    excluding: str | None = None,
) -> list[tuple[Inline, ...]]:
    """Filas (encabezado y datos) que cumplen un predicado.

    Rehúsa si una tabla con filas que cumplen el predicado no es uniforme: no
    se puede saber qué celda es cuál.
    """
    found: list[tuple[Inline, ...]] = []
    for table in document.tables:
        if sections is not None and table.section not in sections:
            continue
        if excluding is not None and table.section == excluding:
            continue
        matches = [
            row for row in (*table.header, *table.rows) if row and predicate(row)
        ]
        if matches and table.malformed:
            raise InterpretationError(
                f"{document.path}:{table.line}: table rows do not have the same"
                " number of cells as its header"
            )
        found += matches
    return found


def first_cell(pattern: str) -> Callable[[tuple[Inline, ...]], bool]:
    """Predicado: la primera celda empieza por el patrón (con límite de palabra)."""
    expression = re.compile(pattern)
    return lambda row: expression.match(row[0].plain) is not None


def first_cell_values(
    document: DocumentStructure,
    pattern: str,
    **options: Any,
) -> list[str]:
    """Primer grupo del patrón en la primera celda de cada fila que lo cumple."""
    expression = re.compile(pattern)
    values = []
    for row in rows_where(document, first_cell(pattern), **options):
        match = expression.match(row[0].plain)
        assert match is not None
        values.append(match.group(1))
    return values


def flow_state(inline: Inline) -> tuple[str, str | None, bool, bool] | None:
    """Identificador y estado de un flujo según su marca explícita.

    Devuelve None si el elemento no es un flujo (no empieza por la negrita
    `AN.` o `EN.`); el estado es None si la marca falta o es desconocida.
    """
    segments = inline.leading()
    if not segments or segments[0].kind != STRONG:
        return None
    identifier = FLOW_IDENTIFIER.match(segments[0].text)
    if identifier is None:
        return None
    mark = (
        FLOW_STATE.match(segments[1].text.strip())
        if len(segments) > 1 and segments[1].kind == LITERAL
        else None
    )
    if mark is None or mark.group(1) not in FLOW_STATES:
        return identifier.group(1), None, False, False
    return (
        identifier.group(1),
        mark.group(1),
        mark.group(2) is not None,
        mark.group(3) is not None,
    )


def _use_case_identity(
    document: DocumentStructure, sources: Sources
) -> tuple[str, str]:
    """Identificador y definición de una especificación, o error si faltan."""
    name = sources.relative(document.path)
    title = document.title.plain if document.title is not None else ""
    identifier = USE_CASE_TITLE.match(title)
    status = document.fields.get("Estado")
    if identifier is None or status is None or not status.plain:
        raise SpecificationError(f"{name}: missing title or Estado field")
    if document.path.name[3:5] != identifier.group(1)[3:]:
        raise SpecificationError(
            f"{name}: title {identifier.group(1)} does not match the file name"
        )
    head = STATUS_HEAD.match(status.plain)
    definition = head.group(0).strip().lower().split()[0] if head else ""
    return identifier.group(1), definition


def add_flow(counts: UseCaseCounts, name: str, content: Inline) -> None:
    """Cuenta un elemento de lista si es un flujo, con su estado."""
    state = flow_state(content)
    if state is None:
        return
    flow, value, conditioned, proposed = state
    counts.flows.append((flow, value))
    if flow.startswith("A"):
        counts.alternatives += 1
    else:
        counts.exceptions += 1
    if value is None:
        counts.problems.append(f"{name}: {flow} has no valid [estado: ...] mark")
        return
    counts.states[value] += 1
    counts.conditioned += conditioned
    counts.proposed += proposed
    if value != "implementado":
        (counts.proposed_flows if proposed else counts.pending_flows).append(flow)


def use_case_counts(document: DocumentStructure, sources: Sources) -> UseCaseCounts:
    """Conteos de una especificación de caso de uso."""
    identifier, definition = _use_case_identity(document, sources)
    counts = UseCaseCounts(
        identifier=identifier,
        definition=definition,
        provenance=sources.relative(document.path),
    )
    verification = document.fields.get("Verificación")
    if verification and "pruebas automáticas" in verification.plain:
        counts.verification = "prueba en desarrollo"
    for section in FLOW_SECTIONS:
        for item in document.section_lists(section, ordered=False):
            add_flow(counts, document.path.name, item.content)
    counts.basic_pending = bool(
        re.search(r"Implementación: (ausente|parcial)", document.fields["Estado"].plain)
    )
    counts.rules = len(set(REFERENCES["BR"].findall(document.text)))
    counts.supplementary = len(set(REFERENCES["SUP"].findall(document.text)))
    counts.criteria = len(document.section_lists(CRITERIA_SECTION, ordered=True))
    counts.needs_windows = "Windows" in document.strong
    counts.steps = [
        (item.number or 0, item.content)
        for item in document.section_lists(BASIC_FLOW_SECTION, ordered=True)
    ]
    if not counts.steps:
        counts.problems.append(
            f"{document.path.name}: {identifier} basic flow has no steps"
        )
    return counts


def use_case_rows(sources: Sources) -> list[UseCaseCounts]:
    """Conteos de las especificaciones que se pudieron interpretar."""
    return sources.use_cases()[0]


def functional_requirements(
    sources: Sources,
) -> tuple[list[FunctionalRequirement], int]:
    """FR derivados de los flujos básicos y número total de pasos básicos."""
    requirements: list[FunctionalRequirement] = []
    steps = 0
    for counts in use_case_rows(sources):
        for number, step in counts.steps:
            steps += 1
            if not SYSTEM_STEP.search(step.plain):
                continue
            requirements.append(
                FunctionalRequirement(
                    identifier=f"FR-{counts.identifier[3:]}.{number}",
                    use_case=counts.identifier,
                    step=number,
                    capability=step,
                    definition=counts.definition,
                    basic_pending=counts.basic_pending,
                )
            )
    return requirements, steps


def defined_identifiers(sources: Sources) -> dict[str, set[str]]:
    """Identificadores definidos en cada artefacto canónico."""
    model = sources.require(USE_CASE_MODEL)
    use_cases = {path.name[3:5] for path in sources.use_case_paths()}
    use_cases |= set(first_cell_values(model, r"UC-(\d{2})$"))
    analysis = sources.require(ANALYSIS)
    decisions = set(first_cell_values(analysis, r"D-(\d{1,2})\b"))
    decisions |= {
        match.group(1)
        for heading in analysis.headings
        if heading.level == 3
        and (match := re.match(r"D-(\d{1,2})\b", heading.title.plain))
    }
    return {
        "UC": use_cases,
        "BR": set(first_cell_values(sources.require(BUSINESS_RULES), r"BR-(\d{2})\b")),
        "SUP": set(
            first_cell_values(sources.require(SUPPLEMENTARY), r"SUP-([A-Z]+\d{2})$")
        ),
        "D": decisions,
        "R": set(first_cell_values(sources.require(RISK_LIST), r"R-(\d{2})$")),
        "FR": {
            requirement.identifier.removeprefix("FR-")
            for requirement in functional_requirements(sources)[0]
        },
    }


def definitions(sources: Sources) -> dict[str, list[str]]:
    """Definiciones de cada catálogo que no pueden repetirse, con su documento.

    Cuenta las especificaciones por número, las filas de BR fuera de «Reglas
    retiradas» (que conserva versiones anteriores con el mismo identificador),
    las filas de SUP y los encabezados de tercer nivel `D-N` del análisis. La
    lista de riesgos y el modelo de casos de uso repiten identificadores en
    varias tablas a propósito y no se miden aquí.
    """
    analysis = sources.require(ANALYSIS)
    return {
        f"{(sources.documentation / USE_CASE_DIRECTORY).as_posix()}": [
            f"UC-{path.name[3:5]}" for path in sources.use_case_paths()
        ],
        sources.display(BUSINESS_RULES): [
            f"BR-{value}"
            for value in first_cell_values(
                sources.require(BUSINESS_RULES),
                r"BR-(\d{2})\b",
                excluding=RETIRED_RULES,
            )
        ],
        sources.display(SUPPLEMENTARY): [
            f"SUP-{value}"
            for value in first_cell_values(
                sources.require(SUPPLEMENTARY), r"SUP-([A-Z]+\d{2})$"
            )
        ],
        sources.display(ANALYSIS): [
            match.group(1)
            for heading in analysis.headings
            if heading.level == 3
            and (match := re.match(r"(D-\d{1,2})\b", heading.title.plain))
        ],
    }


def use_cases_in(text: str) -> set[str]:
    """Casos de uso citados en un texto, con los rangos «UC-NN a UC-MM»."""
    cited = set(REFERENCES["UC"].findall(text))
    for first, last in UC_RANGE.findall(text):
        cited |= {f"{number:02d}" for number in range(int(first), int(last) + 1)}
    return {f"UC-{number}" for number in cited}


def relation_rows(sources: Sources, stem: Path, prefix: str) -> dict[str, set[str]]:
    """Casos de uso de cada fila `<prefijo>N` de una tabla de relaciones."""
    document = sources.document(stem)
    if document is None:
        return {}
    pattern = rf"{re.escape(prefix)}\d+$"
    rows: dict[str, set[str]] = {}
    for row in rows_where(document, first_cell(pattern)):
        rows[row[0].plain] = use_cases_in(" | ".join(cell.plain for cell in row[1:]))
    return rows


def region_rows(
    document: DocumentStructure, name: str, *, use_cases_only: bool = False
) -> list[list[str]] | None:
    """Celdas de las filas de datos de las tablas entre marcas, o None sin marcas.

    Con `use_cases_only`, las filas (también de encabezado) cuya primera celda
    empieza por `UC-`.
    """
    tables = document.regions.get(name)
    if tables is None:
        return None
    rows: list[list[str]] = []
    for table in tables:
        candidates = (*table.header, *table.rows) if use_cases_only else table.rows
        selected = [
            [cell.plain for cell in row]
            for row in candidates
            if row and (not use_cases_only or row[0].plain.startswith("UC-"))
        ]
        if selected and table.malformed:
            raise InterpretationError(
                f"{document.path}:{table.line}: table {name} rows do not have the"
                " same number of cells as its header"
            )
        rows += selected
    return rows


def rules_in(sources: Sources, *sections: str) -> set[str]:
    """Reglas de negocio de unas secciones del catálogo."""
    return {
        f"BR-{value}"
        for value in first_cell_values(
            sources.require(BUSINESS_RULES), r"BR-(\d{2})$", sections=sections
        )
    }


def supplementary_statuses(sources: Sources) -> list[tuple[str, str]]:
    """Identificador y estado (segunda celda) de cada requisito suplementario."""
    rows = rows_where(
        sources.require(SUPPLEMENTARY),
        lambda row: (
            len(row) > 1 and re.match(r"SUP-[A-Z]+\d{2}$", row[0].plain) is not None
        ),
    )
    return [(row[0].plain, row[1].plain) for row in rows]


def pending_identifiers(sources: Sources) -> tuple[set[str], set[str]]:
    """Reglas aprobadas sin implementar o propuestas y suplementarios pendientes."""
    rules = rules_in(sources, APPROVED_PENDING_RULES, PROPOSED_RULES)
    supplementary = {
        identifier
        for identifier, status in supplementary_statuses(sources)
        if PENDING_SUPPLEMENTARY.search(status)
    }
    return rules, supplementary


def horizons(sources: Sources) -> set[str]:
    """Horizontes definidos en la hoja de ruta."""
    roadmap = sources.document(ROADMAP)
    return set(first_cell_values(roadmap, r"(H\d+)\.")) if roadmap else set()


def population_summary(sources: Sources) -> dict[str, int]:
    """Poblaciones medidas: las que no pueden estar vacías y las derivadas."""
    rows = use_case_rows(sources)
    defined = defined_identifiers(sources)
    requirements, steps = functional_requirements(sources)
    return {
        "UC": len(defined["UC"]),
        "specifications": len(sources.use_case_paths()),
        "basic flows": sum(1 for row in rows if row.steps),
        "alternative and exception flows": sum(
            row.alternatives + row.exceptions for row in rows
        ),
        "basic steps": steps,
        "FR": len(requirements),
        "criteria": sum(row.criteria for row in rows),
        "BR": len(defined["BR"]),
        "SUP": len(defined["SUP"]),
        "D": len(defined["D"]),
        "R": len(defined["R"]),
    }


# Poblaciones que una raíz documental de ehangor no puede tener vacías: si el
# lector no encuentra ninguna, no entendió los documentos.
EXPECTED_POPULATIONS = ("specifications", "BR", "SUP", "D", "R", "basic steps")


def refusal_reasons(sources: Sources) -> list[str]:
    """Motivos por los que no se puede emitir un veredicto sobre una raíz."""
    reasons = [
        f"{relative}: canonical input missing"
        for relative in ("README.md", sources.documentation.as_posix())
        if not (sources.root / relative).exists()
    ]
    if not (sources.base / USE_CASE_DIRECTORY).is_dir():
        reasons.append(
            f"{(sources.documentation / USE_CASE_DIRECTORY).as_posix()}:"
            " canonical input missing"
        )
    for stem in (USE_CASE_MODEL, *CATALOGS):
        try:
            if sources.path(stem) is None:
                reasons.append(f"{sources.display(stem)}: canonical input missing")
        except UnresolvedSourceError as error:
            reasons.append(str(error))
    if reasons:
        return reasons
    if not sources.use_case_paths():
        return [
            f"{(sources.documentation / USE_CASE_DIRECTORY).as_posix()}: no use case "
            "specification (empty population)"
        ]
    try:
        summary = population_summary(sources)
    except (InterpretationError, UnresolvedSourceError, MissingSourceError) as error:
        return [str(error)]
    return [
        f"{name}: none found (empty population)"
        for name in EXPECTED_POPULATIONS
        if summary[name] == 0
    ]


def snapshot(sources: Sources) -> dict[str, Any]:
    """Representación comparable de una raíz documental, sin su formato.

    La procedencia se expresa sin sufijo y relativa a la raíz documental, para
    que la misma especificación en Markdown y en RST sea la misma procedencia.
    """

    def stem(path_text: str) -> str:
        path = Path(path_text)
        relative = path.relative_to(sources.documentation)
        return relative.with_suffix("").as_posix()

    rows, problems = sources.use_cases()
    requirements, steps = functional_requirements(sources)

    def neutral(messages: list[str]) -> list[str]:
        return [SUFFIX.sub("", message) for message in messages]

    design = sources.document(DESIGN)
    plan = sources.document(PLAN)
    governance = sources.document(GOVERNANCE)
    return {
        "population": population_summary(sources),
        "use_cases": [
            {
                "identifier": row.identifier,
                "provenance": stem(row.provenance),
                "definition": row.definition,
                "verification": row.verification,
                "basic_pending": row.basic_pending,
                "steps": [[number, text.plain] for number, text in row.steps],
                "flows": [list(flow) for flow in row.flows],
                "conditioned": row.conditioned,
                "proposed": row.proposed,
                "criteria": row.criteria,
                "rules": row.rules,
                "supplementary": row.supplementary,
                "needs_windows": row.needs_windows,
                "problems": neutral(row.problems),
            }
            for row in rows
        ],
        "specification_problems": neutral(problems),
        "functional_requirements": [
            [r.identifier, r.use_case, r.step, r.capability.plain] for r in requirements
        ],
        "basic_steps": steps,
        "defined": {
            kind: sorted(values)
            for kind, values in defined_identifiers(sources).items()
        },
        "rules": {
            section: sorted(rules_in(sources, section))
            for section in (CURRENT_RULES, APPROVED_PENDING_RULES, PROPOSED_RULES)
        },
        "supplementary": supplementary_statuses(sources),
        "relations": {
            prefix: {
                key: sorted(value)
                for key, value in relation_rows(sources, stem_, prefix).items()
            }
            for stem_, prefix in (
                (BUSINESS_REQUIREMENTS, "BReq-"),
                (PROCESSES, "P"),
                (CAPABILITIES, "C"),
            )
        },
        "horizons": sorted(horizons(sources)),
        "tables": {
            name: region_rows(document, name, use_cases_only=document is design)
            for document, names in (
                (design, ("uc-realization", "platform-applicability")),
                (plan, ("e3-dependencies", "e3-coverage")),
                (governance, ("decision-register",)),
            )
            if document is not None
            for name in names
        },
    }


def differences(first: Any, second: Any, location: str = "") -> list[str]:
    """Diferencias entre dos representaciones, con su ubicación."""
    if isinstance(first, dict) and isinstance(second, dict):
        found: list[str] = []
        for key in sorted(set(first) | set(second), key=str):
            where = f"{location}/{key}"
            if key not in first or key not in second:
                found.append(
                    f"{where}: only in {'second' if key not in first else 'first'}"
                )
            else:
                found += differences(first[key], second[key], where)
        return found
    if isinstance(first, list | tuple) and isinstance(second, list | tuple):
        if len(first) != len(second):
            return [f"{location}: {len(first)} elements != {len(second)}"]
        found = []
        for index, (a, b) in enumerate(zip(first, second, strict=True)):
            found += differences(a, b, f"{location}[{index}]")
        return found
    return [] if first == second else [f"{location}: {first!r} != {second!r}"]


def capability_markdown(requirement: FunctionalRequirement) -> str:
    """Capacidad de un FR en Markdown (la del catálogo publicado)."""
    return render_markdown(requirement.capability)


def main(argv: list[str] | None = None) -> int:
    """Compara la representación de dos raíces documentales."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--documentation-root", type=Path, default=DOCUMENTATION_ROOT)
    parser.add_argument("--compare-root", type=Path)
    parser.add_argument("--compare-documentation-root", type=Path)
    parser.add_argument("--json", type=Path, help="write the representation")
    arguments = parser.parse_args(argv)
    sides = [Sources(arguments.root, arguments.documentation_root)]
    if arguments.compare_root or arguments.compare_documentation_root:
        sides.append(
            Sources(
                arguments.compare_root or arguments.root,
                arguments.compare_documentation_root or arguments.documentation_root,
            )
        )
    snapshots = []
    for sources in sides:
        reasons = refusal_reasons(sources)
        if reasons:
            print("\n".join(reasons))
            print("representation: REFUSED (no verdict emitted)")
            return 2
        try:
            snapshots.append(snapshot(sources))
        except (
            InterpretationError,
            UnresolvedSourceError,
            MissingSourceError,
        ) as error:
            print(error)
            print("representation: REFUSED (no verdict emitted)")
            return 2
    print("population: " + json.dumps(snapshots[0]["population"], ensure_ascii=False))
    if arguments.json:
        arguments.json.write_text(
            json.dumps(snapshots[0], ensure_ascii=False, indent=1), "utf-8"
        )
    if len(snapshots) == 1:
        return 0
    found = differences(snapshots[0], snapshots[1])
    for difference in found:
        print(difference)
    print(
        "representation: "
        + ("EQUIVALENT" if not found else f"{len(found)} differences")
    )
    return 0 if not found else 1


if __name__ == "__main__":
    sys.exit(main())
