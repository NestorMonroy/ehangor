"""Verificador del modelo de requisitos sobre documentos RST mínimos.

Cada prueba trabaja sobre una raíz documental mínima en una carpeta temporal.
Hasta la 1.4.0 esos documentos estaban escritos en Markdown; la lectura de
Markdown se retiró (§130) y los mismos casos, con las mismas expectativas, se
escriben en RST (listas de campos, ``list-table``, marcas en comentarios y
literales ``[estado: …]``). Solo cambia el sufijo con que se cita un artefacto
que falta: ``.rst``.
"""

import importlib.util
import subprocess
import sys
from pathlib import Path
from types import ModuleType

import pytest

from tools.documentation.document_structure import Inline
from tools.documentation.rst_reader import read_rst
from tools.requirements.requirements_sources import flow_state

SCRIPT = (
    Path(__file__).parents[3] / "tools" / "requirements" / "check_requirements_model.py"
)
MODULE = "tools.requirements.check_requirements_model"
# Los fixtures de este módulo conservan la raíz anterior a la 1.3.0 para
# probar también la raíz configurable; la raíz por omisión es `doc`.
LEGACY_ROOT = ("--documentation-root", "docs/source")


def row(*cells: str) -> str:
    """Fila de una ``list-table``."""
    first, *rest = cells
    return f"   * - {first}\n" + "".join(f"     - {cell}\n" for cell in rest)


def table(*rows: str, header: tuple[str, ...] | None = None) -> str:
    """``list-table`` con una fila de encabezado opcional."""
    options = "   :header-rows: 1\n" if header else ""
    head = row(*header) if header else ""
    return f".. list-table::\n{options}\n{head}" + "".join(rows)


def region(name: str, content: str = "") -> str:
    """Sección generada entre sus marcas."""
    body = f"{content}\n" if content else ""
    return f".. {name}:start\n\n{body}.. {name}:end\n"


def heading(title: str, adornment: str) -> str:
    """Encabezado subrayado."""
    return f"{title}\n{adornment * len(title)}\n"


def document(title: str, *parts: str) -> str:
    """Documento con título y partes separadas por una línea en blanco."""
    bar = "=" * len(title)
    return "\n".join([f"{bar}\n{title}\n{bar}\n", *parts])


def section(title: str, *parts: str) -> str:
    """Sección de segundo nivel."""
    return "\n".join([heading(title, "-"), *parts])


def subsection(title: str, *parts: str) -> str:
    """Sección de tercer nivel."""
    return "\n".join([heading(title, "~"), *parts])


ALTERNATIVES = """\
- **A1. Uno vigente:** ``[estado: implementado]`` con los valores por defecto.
- **A2. Otro sin implementar** ``[estado: ausente; condicionado]``:
  según :doc:`BR-01 <../business-rules>`.
"""
EXCEPTIONS_HEADING = heading("Excepciones", "-")
USE_CASE = document(
    "UC-01: Encolar",
    ":Estado: aceptado (Responsable). Implementación: parcial.\n"
    ":Verificación: pruebas automáticas en desarrollo.\n",
    section(
        "Flujo básico",
        "1. El User ejecuta ``encolar`` (ver :doc:`UC-01 <uc-01-enqueue>`).\n"
        "2. El sistema valida la URL | sin errores.\n"
        "3. Durante la extracción, el worker publica el título.\n",
    ),
    section("Flujos alternativos", ALTERNATIVES),
    section(
        "Excepciones",
        "- **E1. Uno defectuoso:** ``[estado: defecto]`` **Defecto (R-01):** "
        "falla mal.\n",
    ),
    section("Criterios de aceptación", "1. Funciona.\n"),
    section(
        "Escenarios de prueba",
        table(row("Uno", "**Windows**"), header=("Escenario", "Dónde")),
    ),
)

REALIZATION_HEADER = ("UC", "Responsabilidades", "Diseño")
REALIZATION_ROW = row("UC-01", "Encolar", "Definido")
REALIZATION = table(REALIZATION_ROW, header=REALIZATION_HEADER)
PLATFORM_HEADER = ("UC", "Windows CLI", "Windows GUI", "Android", "iOS", "Condición")
PLATFORM_ROW = row("UC-01", "Disponible", "Futura", "Restringida", "No demostrada", "—")


def design(realization: str = REALIZATION, *platform_rows: str) -> str:
    """Documento de diseño con sus dos tablas entre marcas."""
    rows = platform_rows or (PLATFORM_ROW,)
    return document(
        "Diseño",
        region("uc-realization", realization),
        region("platform-applicability", table(*rows, header=PLATFORM_HEADER)),
    )


DESIGN = design()

DEPENDENCY_HEADER = ("Unidad", "Depende de", "Tipo", "Motivo")
U1_ROW = row("U1", "—", "—", "Primera")
U2_ROW = row("U2", "U1", "Implementación", "Segunda")
COVERAGE_HEADER = ("UC", "Flujos", "Unidad", "Planificación", "Horizonte o condición")
BASIC_ROW = row("UC-01", "Básico, A2", "U1", "Planificado", "E3")
E1_ROW = row("UC-01", "E1", "U2", "Planificado", "E3")


def plan(
    dependencies: tuple[str, ...] = (U1_ROW, U2_ROW),
    coverage: tuple[str, ...] = (BASIC_ROW, E1_ROW),
    extra: str = "",
) -> str:
    """Plan de E3 con sus dependencias y su cobertura entre marcas."""
    parts = [
        region("e3-dependencies", table(*dependencies, header=DEPENDENCY_HEADER)),
        region("e3-coverage", table(*coverage, header=COVERAGE_HEADER)),
    ]
    return document("Plan", *parts, *([extra] if extra else []))


PLAN = plan()
ROADMAP_PATH = "docs/source/product/product-roadmap.rst"
ROADMAP = document(
    "Hoja de ruta",
    table(
        row("H1. Primera", "Algo"),
        row("H5. Posterior", "Otra cosa"),
        header=("Horizonte", "Contenido"),
    ),
)

PLAN_PATH = "docs/source/project-management/iteration-plan-e3.rst"
GOVERNANCE_PATH = "docs/source/project-management/governance.rst"
FUNCTIONAL_PATH = "docs/source/requirements/functional-requirements.rst"
DECISION_HEADER = ("D", "Decisión", "Responsabilidad", "Estado")
D1_ROW = row("D-1", "Algo", "Requisitos", "Aprobada")


def governance(*rows: str) -> str:
    """Gobierno con el registro de decisiones entre marcas (vacío sin filas)."""
    content = table(*rows, header=DECISION_HEADER) if rows else ""
    return document("Gobierno", region("decision-register", content))


GOVERNANCE = governance(D1_ROW)
RULES_PATH = "docs/source/requirements/business-rules.rst"
SUPPLEMENTARY_PATH = "docs/source/requirements/supplementary-specification.rst"
ANALYSIS_PATH = "docs/source/requirements/requirements-analysis.rst"
MODEL_PATH = "docs/source/requirements/use-case-model.rst"
USE_CASE_PATH = "docs/source/requirements/use-cases/uc-01-enqueue.rst"
DESIGN_PATH = "docs/source/architecture/03-target-architecture-and-evolution.rst"
RULES = document("Reglas", table(row("BR-01", "C", "Regla")))
SUPPLEMENTARY = document("Suplementarios", table(row("SUP-F01", "Salida")))


def analysis(*decisions: str) -> str:
    """Análisis con un encabezado de tercer nivel por decisión."""
    return document(
        "Análisis",
        section("Decisiones", *(subsection(d, "Texto.\n") for d in decisions)),
    )


def notes(text: str) -> str:
    """Documento suelto con un texto."""
    return document("Notas", f"{text}\n")


def load_script() -> ModuleType:
    specification = importlib.util.spec_from_file_location("check_model", SCRIPT)
    assert specification is not None and specification.loader is not None
    module = importlib.util.module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def regenerate(root: Path, *options: str, check: bool = False) -> None:
    subprocess.run(
        [sys.executable, "-m", MODULE, "--root", str(root), *options, "--write"],
        check=check,
        capture_output=True,
        timeout=60,
    )


def region_rows(path: Path, name: str) -> list[list[str]]:
    """Filas de datos (texto sin marcas) de las tablas de una sección generada."""
    structure = read_rst(path.read_text("utf-8"), path)
    return [cells for t in structure.regions[name] for cells in t.cells()]


@pytest.fixture
def repository(tmp_path: Path) -> Path:
    write(
        tmp_path / "README.md",
        "# Proyecto\n\n[Modelo](docs/source/requirements/use-case-model.rst)\n",
    )
    write(tmp_path / USE_CASE_PATH, USE_CASE)
    write(
        tmp_path / MODEL_PATH,
        document(
            "Modelo",
            section("Casos de uso", table(row("UC-01", "Encolar"))),
            region("completeness-matrix"),
        ),
    )
    write(tmp_path / RULES_PATH, RULES)
    write(tmp_path / SUPPLEMENTARY_PATH, SUPPLEMENTARY)
    write(tmp_path / ANALYSIS_PATH, analysis("D-1. Algo"))
    write(
        tmp_path / "docs/source/project-management/risk-list.rst",
        document("Riesgos", table(row("R-01", "Riesgo"))),
    )
    write(tmp_path / DESIGN_PATH, DESIGN)
    write(tmp_path / PLAN_PATH, PLAN)
    write(
        tmp_path / FUNCTIONAL_PATH,
        document("FR", region("functional-requirements")),
    )
    write(tmp_path / GOVERNANCE_PATH, GOVERNANCE)
    write(tmp_path / ROADMAP_PATH, ROADMAP)
    regenerate(tmp_path, *LEGACY_ROOT, check=True)
    return tmp_path


def check(root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", MODULE, "--root", str(root), *LEGACY_ROOT],
        capture_output=True,
        text=True,
        check=False,
        timeout=60,
    )


def test_a_coherent_model_passes(repository: Path) -> None:
    result = check(repository)

    assert result.returncode == 0, result.stdout
    assert result.stdout.strip().endswith("requirements model: OK")


def test_the_generated_matrix_counts_flows_by_state(repository: Path) -> None:
    rows = region_rows(repository / MODEL_PATH, "completeness-matrix")

    assert [
        *("UC-01", "aceptado", "2", "1", "1", "0", "1", "0", "1", "0", "1", "0"),
        *("1", "0", "1", "prueba en desarrollo", "Sí"),
    ] in rows


@pytest.mark.parametrize(
    "reference", ["BR-07", "SUP-X09", "D-9", "R-55", "UC-44", "FR-01.9"]
)
def test_an_undefined_identifier_fails(repository: Path, reference: str) -> None:
    write(repository / "docs/source/notes.rst", notes(f"Ver {reference}."))

    result = check(repository)

    assert result.returncode == 1
    assert f"undefined {reference}" in result.stdout


def test_audit_findings_are_not_taken_for_decisions(repository: Path) -> None:
    write(repository / "docs/source/notes.rst", notes("Hallazgo D-01 de la auditoría."))

    assert check(repository).returncode == 0


def with_flow(flow: str) -> str:
    """Especificación con un flujo alternativo más, al final de su lista."""
    return USE_CASE.replace(EXCEPTIONS_HEADING, f"{flow}\n\n{EXCEPTIONS_HEADING}")


def test_an_outdated_matrix_fails_until_it_is_regenerated(repository: Path) -> None:
    write(
        repository / USE_CASE_PATH,
        with_flow("- **A3. Nuevo** ``[estado: ausente]``."),
    )

    a3 = row("UC-01", "E1, A3", "U2", "Planificado", "E3")
    write(repository / PLAN_PATH, plan(coverage=(BASIC_ROW, a3)))
    assert check(repository).returncode == 1
    regenerate(repository, *LEGACY_ROOT, check=True)
    assert check(repository).returncode == 0


def rst_flow(text: str) -> Inline:
    """Contenido RST de un elemento de lista con un flujo."""
    structure = read_rst(f"=\nT\n=\n\n- {text}\n", Path("t.rst"))
    return structure.lists[0].items[0].content


@pytest.mark.parametrize(
    ("text", "state"),
    [
        (
            " ``[estado: implementado]`` con los valores por defecto",
            ("implementado", False, False),
        ),
        (" ``[estado: defecto]`` **Defecto (R-28):** falla", ("defecto", False, False)),
        (" ``[estado: ausente; condicionado]`` (D-1)", ("ausente", True, False)),
        (" ``[estado: sin cualificar]``", ("sin cualificar", False, False)),
        (" ``[estado: ausente; propuesto]``", ("ausente", False, True)),
        (" ``[estado: ausente; condicionado; propuesto]``", ("ausente", True, True)),
    ],
)
def test_flow_state_comes_only_from_the_explicit_mark(
    text: str, state: tuple[str, bool, bool]
) -> None:
    assert flow_state(rst_flow(f"**A1. Título:**{text}")) == ("A1", *state)


@pytest.mark.parametrize(
    "text",
    [
        " (propuesto) sin marca",
        " **Defecto (R-28):** sin marca",
        " ``[estado: quizá]``",
    ],
)
def test_text_without_a_valid_mark_is_not_classified(text: str) -> None:
    assert flow_state(rst_flow(f"**A1. Título:**{text}")) == (
        "A1",
        None,
        False,
        False,
    )


def test_a_flow_without_a_mark_fails(repository: Path) -> None:
    write(repository / USE_CASE_PATH, with_flow("- **A3. Sin marca** (propuesto)."))

    result = check(repository)

    assert result.returncode == 1
    assert "A3 has no valid [estado: ...] mark" in result.stdout


@pytest.mark.parametrize(
    ("text", "message"),
    [
        (design(realization=""), "uc-realization lacks UC-01"),
        (
            design(table(row("UC-01", "Encolar", "Casi"), header=REALIZATION_HEADER)),
            "UC-01 has unknown design state 'Casi'",
        ),
        (
            design(REALIZATION, PLATFORM_ROW.replace("Restringida", "Quizá")),
            "UC-01 has unknown Android state 'Quizá'",
        ),
        (
            design(
                REALIZATION,
                PLATFORM_ROW,
                row("UC-01", "Futura", "Futura", "Restringida", "No demostrada", "—"),
            ),
            "platform-applicability repeats UC-01",
        ),
        (
            design(
                table(
                    REALIZATION_ROW,
                    row("UC-44", "Otro", "Definido"),
                    header=REALIZATION_HEADER,
                )
            ),
            "uc-realization has UC-44, which is not an accepted or candidate use case",
        ),
        (
            DESIGN.replace(".. platform-applicability:start\n", ""),
            "missing platform-applicability markers",
        ),
    ],
    ids=["missing", "unknown-design", "unknown-android", "repeated", "uc-44", "marks"],
)
def test_the_design_tables_cover_each_accepted_use_case_with_known_states(
    repository: Path, text: str, message: str
) -> None:
    write(repository / DESIGN_PATH, text)

    result = check(repository)

    assert result.returncode == 1
    assert message in result.stdout


def test_available_on_windows_requires_automated_tests(repository: Path) -> None:
    write(
        repository / USE_CASE_PATH,
        USE_CASE.replace("pruebas automáticas en desarrollo", "ninguna todavía"),
    )
    regenerate(repository, *LEGACY_ROOT)

    result = check(repository)

    assert result.returncode == 1
    assert "UC-01 is Disponible on Windows CLI without automated tests" in result.stdout


@pytest.mark.parametrize(
    ("text", "messages"),
    [
        (
            plan(coverage=(BASIC_ROW,)),
            ["UC-01 E1 has no unit", "U2 has no Planificado flow"],
        ),
        (
            plan(
                coverage=(BASIC_ROW, row("UC-01", "E1, A2", "U2", "Planificado", "E3"))
            ),
            ["UC-01 A2 is assigned twice"],
        ),
        (
            plan(
                coverage=(BASIC_ROW, row("UC-01", "E1, A1", "U2", "Planificado", "E3"))
            ),
            ["UC-01 A1 is implemented or does not exist"],
        ),
        (
            plan(coverage=(BASIC_ROW, row("UC-01", "E1", "U9", "Planificado", "E3"))),
            ["UC-01 is Planificado with unknown unit U9", "U2 has no Planificado flow"],
        ),
        (
            plan(dependencies=(row("U1", "U2", "Diseño", "Primera"), U2_ROW)),
            ["the unit dependencies have a cycle"],
        ),
        (
            plan(dependencies=(U1_ROW, row("U2", "U7", "Implementación", "Segunda"))),
            ["U2 depends on unknown unit U7"],
        ),
    ],
    ids=["no-unit", "twice", "implemented", "unknown-unit", "cycle", "unknown-dep"],
)
def test_the_e3_plan_covers_each_pending_flow_once_with_acyclic_units(
    repository: Path, text: str, messages: list[str]
) -> None:
    write(repository / PLAN_PATH, text)

    result = check(repository)

    assert result.returncode == 1
    for message in messages:
        assert message in result.stdout


def test_a_pending_rule_or_requirement_needs_a_strategy_in_the_plan(
    repository: Path,
) -> None:
    write(
        repository / RULES_PATH,
        document(
            "Reglas",
            section(
                "2. Reglas aprobadas sin implementar", table(row("BR-01", "C", "Regla"))
            ),
        ),
    )
    write(
        repository / SUPPLEMENTARY_PATH,
        document(
            "Suplementarios",
            table(row("SUP-F01", "**Aceptado, sin implementar:** salida")),
        ),
    )

    result = check(repository)

    assert result.returncode == 1
    assert "BR-01 has no strategy in the plan" in result.stdout
    assert "SUP-F01 has no strategy in the plan" in result.stdout
    write(repository / PLAN_PATH, plan(extra="BR-01 y SUP-F01 en U1.\n"))
    assert check(repository).returncode == 0


PROPOSED_FLOW = "- **A3. Propuesto** ``[estado: ausente; propuesto]``: amplía."
CANDIDATE = document(
    "UC-02: Candidato",
    ":Estado: candidato (pendiente de aprobación). Implementación: ausente.\n"
    ":Verificación: sin evidencia.\n",
    section("Flujo básico", "1. El User propone algo.\n"),
    section(
        "Flujos alternativos",
        "- **A1. Una alternativa** ``[estado: ausente]``: algo.\n",
    ),
)


def add_proposed_flow(repository: Path) -> None:
    write(repository / USE_CASE_PATH, with_flow(PROPOSED_FLOW))
    regenerate(repository, *LEGACY_ROOT)


def test_a_proposed_flow_is_planned_as_a_candidate(repository: Path) -> None:
    add_proposed_flow(repository)
    assert "UC-01 A3 has no unit" in check(repository).stdout

    a3 = row("UC-01", "A3", "U2", "Planificado", "E3")
    write(repository / PLAN_PATH, plan(coverage=(BASIC_ROW, E1_ROW, a3)))
    assert "UC-01 A3 awaits approval and must be Candidato" in check(repository).stdout

    a3 = row("UC-01", "A3", "—", "Candidato", "H5")
    write(repository / PLAN_PATH, plan(coverage=(BASIC_ROW, E1_ROW, a3)))
    assert check(repository).returncode == 0


@pytest.mark.parametrize(
    ("cells", "message"),
    [
        (
            ("UC-01", "E1", "U2", "Quizá", "E3"),
            "UC-01 has unknown planning state 'Quizá'",
        ),
        (
            ("UC-01", "E1", "U9", "Planificado", "E3"),
            "UC-01 is Planificado with unknown unit U9",
        ),
        (("UC-01", "E1", "U2", "Futuro", "H5"), "UC-01 is Futuro but names unit U2"),
        (
            ("UC-01", "E1", "—", "Futuro", "más tarde"),
            "UC-01 is Futuro without a roadmap horizon",
        ),
        (
            ("UC-01", "E1", "—", "Futuro", "H9"),
            "UC-01 is Futuro without a roadmap horizon",
        ),
        (
            ("UC-01", "E1", "—", "Candidato", "H5"),
            "UC-01 E1 is approved and cannot be Candidato",
        ),
        (
            ("UC-01", "E1", "U2", "Bloqueado", "D-1"),
            "UC-01 is Bloqueado without a pending decision",
        ),
        (
            ("UC-01", "E1", "—", "No aplicable", "—"),
            "UC-01 is No aplicable without a reason",
        ),
    ],
)
def test_each_planning_state_needs_its_justification(
    repository: Path, cells: tuple[str, ...], message: str
) -> None:
    write(repository / PLAN_PATH, plan(coverage=(BASIC_ROW, row(*cells))))

    assert message in check(repository).stdout


def test_future_and_blocked_flows_are_valid_with_their_justification(
    repository: Path,
) -> None:
    write(
        repository / GOVERNANCE_PATH,
        governance(D1_ROW, row("D-2", "Otra", "Requisitos", "Pendiente")),
    )
    write(repository / ANALYSIS_PATH, analysis("D-1. Algo", "D-2. Otra"))
    coverage = (
        row("UC-01", "Básico", "U1", "Planificado", "E3"),
        row("UC-01", "A2", "—", "Futuro", "H5"),
        row("UC-01", "E1", "U2", "Bloqueado", "Depende de D-2"),
    )
    write(repository / PLAN_PATH, plan(coverage=coverage))

    result = check(repository)

    assert "UC-01" not in result.stdout.replace("U2 has no Planificado flow", "")
    assert "U2 has no Planificado flow" in result.stdout


def test_a_candidate_use_case_is_planned_as_a_proposal_and_designed_as_a_candidate(
    repository: Path,
) -> None:
    write(
        repository / "docs/source/requirements/use-cases/uc-02-candidate.rst",
        CANDIDATE,
    )
    regenerate(repository, *LEGACY_ROOT)
    result = check(repository)
    assert "UC-02 A1 has no unit" in result.stdout
    assert "UC-02 Básico has no unit" in result.stdout
    assert "uc-realization lacks UC-02" in result.stdout

    uc_02 = row("UC-02", "Básico, A1", "—", "Candidato", "H5")
    write(repository / PLAN_PATH, plan(coverage=(BASIC_ROW, E1_ROW, uc_02)))
    platform = row("UC-02", "Futura", "Futura", "Futura", "No demostrada", "—")

    def candidate_design(state: str) -> str:
        realization = table(
            REALIZATION_ROW,
            row("UC-02", "Propuesta", state),
            header=REALIZATION_HEADER,
        )
        return design(realization, PLATFORM_ROW, platform)

    write(repository / DESIGN_PATH, candidate_design("Definido"))
    assert (
        "UC-02 must be 'Candidato' only if it is a candidate"
        in check(repository).stdout
    )

    write(repository / DESIGN_PATH, candidate_design("Candidato"))
    assert check(repository).returncode == 0


def test_a_proposal_is_not_mixed_with_approved_requirements(repository: Path) -> None:
    write(
        repository / RULES_PATH,
        document(
            "Reglas",
            section(
                "2. Reglas aprobadas sin implementar", table(row("BR-01", "C", "Regla"))
            ),
            section(
                "5. Reglas propuestas",
                table(row("BR-01", "C", "Regla"), row("BR-02", "C", "Otra")),
            ),
        ),
    )
    write(
        repository / SUPPLEMENTARY_PATH,
        document(
            "Suplementarios", table(row("SUP-F01", "**Aceptado; propuesto:** salida"))
        ),
    )

    result = check(repository)

    assert "BR-01 is both proposed and approved" in result.stdout
    assert "SUP-F01 is both proposed and accepted" in result.stdout
    assert "BR-02 has no strategy in the plan" in result.stdout


@pytest.mark.parametrize(
    ("rows", "message"),
    [
        ((), "D-1 is not registered"),
        ((D1_ROW, D1_ROW), "D-1 is registered twice"),
        (
            (D1_ROW, row("D-9", "Otra", "Requisitos", "Aprobada")),
            "D-9 is not a defined decision",
        ),
        ((row("D-1", "Algo", "Requisitos", "Quizá"),), "D-1 has unknown state 'Quizá'"),
    ],
    ids=["missing", "twice", "undefined", "unknown-state"],
)
def test_the_decision_register_lists_each_decision_once_with_a_known_state(
    repository: Path, rows: tuple[str, ...], message: str
) -> None:
    write(repository / GOVERNANCE_PATH, governance(*rows))

    result = check(repository)

    assert result.returncode == 1
    assert message in result.stdout


def test_a_missing_decision_register_fails(repository: Path) -> None:
    (repository / GOVERNANCE_PATH).unlink()

    assert "governance.rst: missing" in check(repository).stdout


def test_a_business_rule_defined_twice_fails(repository: Path) -> None:
    rules = repository / RULES_PATH
    rules.write_text(
        rules.read_text("utf-8") + row("BR-01", "C", "Otra regla"), "utf-8"
    )

    result = check(repository)

    assert result.returncode == 1
    assert "business-rules.rst: BR-01 defined 2 times" in result.stdout


def test_a_retired_version_of_a_rule_is_not_a_duplicate(repository: Path) -> None:
    retired = section("4. Reglas retiradas", table(row("BR-01 (versión 1.0)", "Antes")))
    write(repository / RULES_PATH, RULES + "\n" + retired)

    result = check(repository)

    assert result.returncode == 0, result.stdout


def test_a_supplementary_requirement_defined_twice_fails(repository: Path) -> None:
    supplementary = repository / SUPPLEMENTARY_PATH
    supplementary.write_text(
        supplementary.read_text("utf-8") + row("SUP-F01", "Otra salida"), "utf-8"
    )

    assert "SUP-F01 defined 2 times" in check(repository).stdout


def test_two_specifications_with_the_same_number_fail(repository: Path) -> None:
    specifications = repository / "docs/source/requirements/use-cases"
    write(
        specifications / "uc-01-copy.rst",
        (specifications / "uc-01-enqueue.rst").read_text("utf-8"),
    )

    assert "use-cases: UC-01 defined 2 times" in check(repository).stdout


def test_an_empty_root_is_refused_without_a_verdict(tmp_path: Path) -> None:
    result = check(tmp_path)

    assert result.returncode == 2, result.stdout
    assert "README.md: canonical input missing" in result.stdout
    assert result.stdout.strip().endswith(
        "requirements model: REFUSED (no verdict emitted)"
    )
    assert "Traceback" not in result.stderr


def test_an_empty_use_case_population_is_refused(repository: Path) -> None:
    for specification in (repository / "docs/source/requirements/use-cases").glob(
        "uc-*.rst"
    ):
        specification.unlink()

    result = check(repository)

    assert result.returncode == 2, result.stdout
    assert "no use case specification (empty population)" in result.stdout


def test_a_missing_use_case_model_is_refused(repository: Path) -> None:
    (repository / MODEL_PATH).unlink()

    result = check(repository)

    assert result.returncode == 2, result.stdout
    assert "use-case-model.rst: canonical input missing" in result.stdout


def test_the_refusal_disappears_when_the_population_exists(repository: Path) -> None:
    # Control de anulación: la misma raíz con su especificación vuelve a medir.
    specifications = repository / "docs/source/requirements/use-cases"
    text = (specifications / "uc-01-enqueue.rst").read_text("utf-8")
    (specifications / "uc-01-enqueue.rst").unlink()
    assert check(repository).returncode == 2

    write(specifications / "uc-01-enqueue.rst", text)

    assert check(repository).returncode == 0


def test_fr_are_derived_only_from_steps_of_the_system(repository: Path) -> None:
    catalog = repository / FUNCTIONAL_PATH
    rows = region_rows(catalog, "functional-requirements")

    assert ["FR-01.2", "UC-01 paso 2", "El sistema valida la URL | sin errores."] in [
        cells[:3] for cells in rows
    ]
    assert any(
        cells[:2] == ["FR-01.3", "UC-01 paso 3"]
        and cells[2].startswith("Durante la extracción, el worker")
        for cells in rows
    )
    text = catalog.read_text("utf-8")
    assert "FR-01.1" not in text
    assert "Pasos de flujos básicos: **3**" in text


def test_a_cited_fr_must_exist(repository: Path) -> None:
    write(repository / "docs/source/notes.rst", notes("Ver FR-01.2 y FR-01.3."))

    assert check(repository).returncode == 0


def test_an_outdated_fr_catalog_fails_until_it_is_regenerated(
    repository: Path,
) -> None:
    write(
        repository / USE_CASE_PATH,
        USE_CASE.replace("El sistema valida la URL", "El sistema normaliza la URL"),
    )

    result = check(repository)

    assert result.returncode == 1
    assert "functional-requirements is out of date" in result.stdout
    regenerate(repository, *LEGACY_ROOT, check=True)
    assert check(repository).returncode == 0
    assert "normaliza" in (repository / FUNCTIONAL_PATH).read_text("utf-8")


def test_a_fr_catalog_without_markers_fails(repository: Path) -> None:
    write(repository / FUNCTIONAL_PATH, document("FR"))

    result = check(repository)

    assert result.returncode == 1
    assert "missing functional-requirements markers" in result.stdout


TRACEABILITY_PATH = "docs/source/requirements/traceability.rst"
BREQ_ROW = row("BReq-01", "Encolar", "UC-01")


def write_traceability(
    root: Path, capability: str = row("C01", "Encolar", "UC-01")
) -> None:
    write(
        root / "docs/source/requirements/business-requirements.rst",
        document("BReq", table(BREQ_ROW)),
    )
    write(
        root / "docs/source/analysis/processes.rst",
        document("P", table(row("P1", "Obtener", "UC-01"))),
    )
    write(
        root / "docs/source/analysis/capabilities.rst", document("C", table(capability))
    )
    write(root / TRACEABILITY_PATH, document("T", region("traceability-matrix")))
    regenerate(root, *LEGACY_ROOT)


def test_the_traceability_matrix_relates_each_use_case(repository: Path) -> None:
    write_traceability(repository)

    rows = region_rows(repository / TRACEABILITY_PATH, "traceability-matrix")
    assert check(repository).returncode == 0
    assert ["UC-01", "aceptado", "BReq-01", "P1", "C01", "2", "1", "2", "1"] in [
        cells[:9] for cells in rows
    ]


def test_ranges_of_use_cases_count_as_relations() -> None:
    module = load_script()

    assert module.use_cases_in("UC-33 a UC-35; UC-41") == {
        "UC-33",
        "UC-34",
        "UC-35",
        "UC-41",
    }


def test_a_use_case_without_capability_fails(repository: Path) -> None:
    write_traceability(repository, capability=row("C01", "Otra cosa", "UC-02"))

    result = check(repository)

    assert result.returncode == 1
    assert "UC-01 has no capability" in result.stdout


def test_an_outdated_traceability_matrix_fails(repository: Path) -> None:
    write_traceability(repository)
    write(
        repository / "docs/source/requirements/business-requirements.rst",
        document("BReq", table(BREQ_ROW, row("BReq-02", "Más", "UC-01"))),
    )

    result = check(repository)

    assert result.returncode == 1
    assert "traceability-matrix is out of date" in result.stdout


def move_documentation_to_doc(repository: Path) -> None:
    (repository / "docs" / "source").rename(repository / "doc")
    (repository / "docs").rmdir()
    write(
        repository / "README.md",
        "# Proyecto\n\n[Modelo](doc/requirements/use-case-model.rst)\n",
    )


def check_with(root: Path, documentation: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [
            sys.executable,
            "-m",
            MODULE,
            "--root",
            str(root),
            "--documentation-root",
            documentation,
        ],
        capture_output=True,
        text=True,
        check=False,
        timeout=60,
    )


@pytest.mark.parametrize("documentation", ["docs/source", "doc"])
def test_the_model_is_verified_under_the_configured_documentation_root(
    repository: Path, documentation: str
) -> None:
    if documentation == "doc":
        move_documentation_to_doc(repository)

    assert check_with(repository, documentation).returncode == 0
    write(repository / documentation / "notes.rst", notes("Ver UC-99."))
    result = check_with(repository, documentation)
    assert result.returncode == 1
    assert f"{documentation}/notes.rst: undefined UC-99" in result.stdout


def test_a_documentation_root_that_does_not_exist_is_refused(
    repository: Path,
) -> None:
    move_documentation_to_doc(repository)

    result = check_with(repository, "docs/source")

    assert result.returncode == 2
    assert "docs/source: canonical input missing" in result.stdout


def test_generated_sections_are_written_under_the_configured_root(
    repository: Path,
) -> None:
    move_documentation_to_doc(repository)
    model = repository / "doc/requirements/use-case-model.rst"
    text = model.read_text("utf-8")
    marker = ".. completeness-matrix:start"
    start = text.index(marker) + len(marker)
    end = text.index(".. completeness-matrix:end")
    model.write_text(text[:start] + "\n\n" + text[end:], "utf-8")
    assert "completeness-matrix is out of date" in check_with(repository, "doc").stdout

    regenerate(repository, "--documentation-root", "doc", check=True)

    assert check_with(repository, "doc").returncode == 0


def test_a_catalog_in_markdown_is_refused(repository: Path) -> None:
    # La lectura de Markdown se retiró en la 1.4.0 (§130): un artefacto que
    # solo existe en Markdown es un formato no reconocido, sin veredicto.
    rules = repository / RULES_PATH
    rules.rename(rules.with_suffix(".md"))

    result = check(repository)

    assert result.returncode == 2
    assert "requirements/business-rules: unrecognized format (business-rules.md)" in (
        result.stdout
    )
