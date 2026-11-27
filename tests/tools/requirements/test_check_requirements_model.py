import importlib.util
import subprocess
import sys
from pathlib import Path
from types import ModuleType

import pytest

SCRIPT = (
    Path(__file__).parents[3] / "tools" / "requirements" / "check_requirements_model.py"
)

USE_CASE = """# UC-01: Encolar

- **Estado:** aceptado (Responsable). Implementación: parcial.
- **Verificación:** pruebas automáticas en desarrollo.

## Flujo básico

1. El User ejecuta `encolar` (ver [UC-01](uc-01-enqueue.md)).
2. El sistema valida la URL | sin errores.
3. Durante la extracción, el worker publica el título.

## Flujos alternativos

- **A1. Uno vigente:** `[estado: implementado]` con los valores por defecto.
- **A2. Otro sin implementar** `[estado: ausente; condicionado]`:
  según [BR-01](../business-rules.md).

## Excepciones

- **E1. Uno defectuoso:** `[estado: defecto]` **Defecto (R-01):** falla mal.

## Criterios de aceptación

1. Funciona.

## Escenarios de prueba

| Escenario | Dónde |
|---|---|
| Uno | **Windows** |
"""

DESIGN = """# Diseño

<!-- uc-realization:start -->
| UC | Responsabilidades | Diseño |
|---|---|---|
| UC-01 | Encolar | Definido |
<!-- uc-realization:end -->

<!-- platform-applicability:start -->
| UC | Windows CLI | Windows GUI | Android | iOS | Condición |
|---|---|---|---|---|---|
| UC-01 | Disponible | Futura | Restringida | No demostrada | — |
<!-- platform-applicability:end -->
"""

PLAN = """# Plan

<!-- e3-dependencies:start -->
| Unidad | Depende de | Tipo | Motivo |
|---|---|---|---|
| U1 | — | — | Primera |
| U2 | U1 | Implementación | Segunda |
<!-- e3-dependencies:end -->

<!-- e3-coverage:start -->
| UC | Flujos | Unidad | Planificación | Horizonte o condición |
|---|---|---|---|---|
| UC-01 | Básico, A2 | U1 | Planificado | E3 |
| UC-01 | E1 | U2 | Planificado | E3 |
<!-- e3-coverage:end -->
"""
ROADMAP_PATH = "docs/source/product/product-roadmap.md"
ROADMAP = """# Hoja de ruta

| Horizonte | Contenido |
|---|---|
| H1. Primera | Algo |
| H5. Posterior | Otra cosa |
"""


PLAN_PATH = "docs/source/project-management/iteration-plan-e3.md"
GOVERNANCE_PATH = "docs/source/project-management/governance.md"
FUNCTIONAL_PATH = "docs/source/requirements/functional-requirements.md"
GOVERNANCE = """# Gobierno

<!-- decision-register:start -->
| D | Decisión | Responsabilidad | Estado |
|---|---|---|---|
| D-1 | Algo | Requisitos | Aprobada |
<!-- decision-register:end -->
"""
COMPLIANCE_PATH = "docs/source/project-management/compliance-matrix.md"
COMPLIANCE = """# Cumplimiento

<!-- compliance-scopes:start -->
<!-- compliance-scopes:end -->

<!-- compliance-obligations:start -->
| Id | Procedencia | Tipo | Obligación | Ámbito | Estado | Evidencia | Pendiente |
|---|---|---|---|---|---|---|---|
| I100-01 | 1.0.0, §1 | Apartado | Objetivo | Propósito | `NOT_APPLICABLE` | — | — |
| I100-02 | 1.0.0, §2 | Obligación | Identidad | Identidad | `SATISFIED` | ADR | — |
| I100-03 | 1.0.0, §3 | Obligación | Nombre | Identidad | `SATISFIED` | ADR | — |
<!-- compliance-obligations:end -->
"""


def load_script() -> ModuleType:
    specification = importlib.util.spec_from_file_location("check_model", SCRIPT)
    assert specification is not None and specification.loader is not None
    module = importlib.util.module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


@pytest.fixture
def repository(tmp_path: Path) -> Path:
    write(
        tmp_path / "README.md",
        "# Proyecto\n\n[Modelo](docs/source/requirements/use-case-model.md)\n",
    )
    write(tmp_path / "docs/source/requirements/use-cases/uc-01-enqueue.md", USE_CASE)
    write(
        tmp_path / "docs/source/requirements/use-case-model.md",
        "# Modelo\n\n## Casos de uso\n\n| UC-01 | Encolar |\n\n"
        "<!-- completeness-matrix:start -->\n<!-- completeness-matrix:end -->\n",
    )
    write(
        tmp_path / "docs/source/requirements/business-rules.md",
        "# Reglas\n\n| BR-01 | C | Regla |\n",
    )
    write(
        tmp_path / "docs/source/requirements/supplementary-specification.md",
        "# Suplementarios\n\n| SUP-F01 | Salida |\n",
    )
    write(
        tmp_path / "docs/source/requirements/requirements-analysis.md",
        "# Análisis\n\n### D-1. Algo\n",
    )
    write(
        tmp_path / "docs/source/project-management/risk-list.md",
        "# Riesgos\n\n| R-01 | Riesgo |\n",
    )
    write(
        tmp_path / "docs/source/architecture/03-target-architecture-and-evolution.md",
        DESIGN,
    )
    write(tmp_path / "docs/source/project-management/iteration-plan-e3.md", PLAN)
    write(
        tmp_path / FUNCTIONAL_PATH,
        "# FR\n\n<!-- functional-requirements:start -->\n"
        "<!-- functional-requirements:end -->\n",
    )
    write(tmp_path / GOVERNANCE_PATH, GOVERNANCE)
    write(tmp_path / COMPLIANCE_PATH, COMPLIANCE)
    write(tmp_path / ROADMAP_PATH, ROADMAP)
    subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(tmp_path), "--write"],
        check=True,
        capture_output=True,
        timeout=60,
    )
    return tmp_path


def check(root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(root)],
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
    model = (repository / "docs/source/requirements/use-case-model.md").read_text(
        "utf-8"
    )

    assert (
        "| UC-01 | aceptado | 2 | 1 | 1 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 1 "
        "| prueba en desarrollo | Sí |" in model
    )


def test_a_broken_link_fails(repository: Path) -> None:
    write(
        repository / "docs/source/notes.md",
        "[Falta](missing.md) y [ancla](notes.md#nope)\n",
    )

    result = check(repository)

    assert result.returncode == 1
    assert "docs/source/notes.md: missing missing.md" in result.stdout
    assert "docs/source/notes.md: missing anchor notes.md#nope" in result.stdout


def test_a_broken_link_in_third_party_material_is_reported_but_does_not_fail(
    repository: Path,
) -> None:
    write(
        repository / "docs/source/knowledge-base/references/guide.md",
        "[Falta](/glossary/case.md)\n",
    )

    result = check(repository)

    assert result.returncode == 0
    assert "third-party (not modified, not failing): 1" in result.stdout


@pytest.mark.parametrize(
    "reference", ["BR-07", "SUP-X09", "D-9", "R-55", "UC-44", "FR-01.9"]
)
def test_an_undefined_identifier_fails(repository: Path, reference: str) -> None:
    write(repository / "docs/source/notes.md", f"Ver {reference}.\n")

    result = check(repository)

    assert result.returncode == 1
    assert f"undefined {reference}" in result.stdout


def test_audit_findings_are_not_taken_for_decisions(repository: Path) -> None:
    write(repository / "docs/source/notes.md", "Hallazgo D-01 de la auditoría.\n")

    assert check(repository).returncode == 0


def test_an_outdated_matrix_fails_until_it_is_regenerated(repository: Path) -> None:
    use_case = repository / "docs/source/requirements/use-cases/uc-01-enqueue.md"
    use_case.write_text(
        USE_CASE.replace(
            "## Excepciones", "- **A3. Nuevo** `[estado: ausente]`.\n\n## Excepciones"
        ),
        encoding="utf-8",
    )

    write(repository / PLAN_PATH, PLAN.replace("| E1 | U2 |", "| E1, A3 | U2 |"))
    assert check(repository).returncode == 1
    subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(repository), "--write"],
        check=True,
        capture_output=True,
        timeout=60,
    )
    assert check(repository).returncode == 0


@pytest.mark.parametrize(
    ("text", "state"),
    [
        (
            " `[estado: implementado]` con los valores por defecto",
            ("implementado", False, False),
        ),
        (" `[estado: defecto]` **Defecto (R-28):** falla", ("defecto", False, False)),
        (" `[estado: ausente; condicionado]` (D-1)", ("ausente", True, False)),
        (" `[estado: sin cualificar]`", ("sin cualificar", False, False)),
        (" `[estado: ausente; propuesto]`", ("ausente", False, True)),
        (" `[estado: ausente; condicionado; propuesto]`", ("ausente", True, True)),
    ],
)
def test_flow_state_comes_only_from_the_explicit_mark(
    text: str, state: tuple[str, bool, bool]
) -> None:
    assert load_script().flow_state(text) == state


@pytest.mark.parametrize(
    "text",
    [" (propuesto) sin marca", " **Defecto (R-28):** sin marca", " `[estado: quizá]`"],
)
def test_text_without_a_valid_mark_is_not_classified(text: str) -> None:
    assert load_script().flow_state(text) is None


def test_a_flow_without_a_mark_fails(repository: Path) -> None:
    use_case = repository / "docs/source/requirements/use-cases/uc-01-enqueue.md"
    use_case.write_text(
        USE_CASE.replace(
            "## Excepciones", "- **A3. Sin marca** (propuesto).\n\n## Excepciones"
        ),
        encoding="utf-8",
    )

    result = check(repository)

    assert result.returncode == 1
    assert "A3 has no valid [estado: ...] mark" in result.stdout


@pytest.mark.parametrize(
    ("heading", "anchor"),
    [
        (
            "8.2 Clasificación de las pruebas (2026-11-26, `main`)",
            "82-clasificación-de-las-pruebas-2026-11-26-main",
        ),
        (
            "D-8. Actualizar yt-dlp desde el programa",
            "d-8-actualizar-yt-dlp-desde-el-programa",
        ),
    ],
)
def test_anchors_follow_github_rules(heading: str, anchor: str) -> None:
    assert load_script().github_anchor(heading) == anchor


DESIGN_PATH = "docs/source/architecture/03-target-architecture-and-evolution.md"


@pytest.mark.parametrize(
    ("change", "message"),
    [
        (
            ("| UC-01 | Encolar | Definido |\n", ""),
            "uc-realization lacks UC-01",
        ),
        (
            ("| UC-01 | Encolar | Definido |", "| UC-01 | Encolar | Casi |"),
            "UC-01 has unknown design state 'Casi'",
        ),
        (
            ("| Restringida |", "| Quizá |"),
            "UC-01 has unknown Android state 'Quizá'",
        ),
        (
            ("| UC-01 | Disponible |", "| UC-01 | Disponible |\n| UC-01 | Futura |"),
            "platform-applicability repeats UC-01",
        ),
        (
            (
                "<!-- uc-realization:end -->",
                "| UC-44 | Otro | Definido |\n<!-- uc-realization:end -->",
            ),
            "uc-realization has UC-44, which is not an accepted or candidate use case",
        ),
        (
            ("<!-- platform-applicability:start -->", ""),
            "missing platform-applicability markers",
        ),
    ],
)
def test_the_design_tables_cover_each_accepted_use_case_with_known_states(
    repository: Path, change: tuple[str, str], message: str
) -> None:
    write(repository / DESIGN_PATH, DESIGN.replace(*change))

    result = check(repository)

    assert result.returncode == 1
    assert message in result.stdout


def test_available_on_windows_requires_automated_tests(repository: Path) -> None:
    use_case = repository / "docs/source/requirements/use-cases/uc-01-enqueue.md"
    use_case.write_text(
        USE_CASE.replace("pruebas automáticas en desarrollo", "ninguna todavía"),
        encoding="utf-8",
    )
    subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(repository), "--write"],
        check=False,
        capture_output=True,
        timeout=60,
    )

    result = check(repository)

    assert result.returncode == 1
    assert "UC-01 is Disponible on Windows CLI without automated tests" in result.stdout


@pytest.mark.parametrize(
    ("change", "messages"),
    [
        (
            ("| UC-01 | E1 | U2 | Planificado | E3 |\n", ""),
            ["UC-01 E1 has no unit", "U2 has no Planificado flow"],
        ),
        (
            ("| UC-01 | E1 | U2 |", "| UC-01 | E1, A2 | U2 |"),
            ["UC-01 A2 is assigned twice"],
        ),
        (
            ("| UC-01 | E1 | U2 |", "| UC-01 | E1, A1 | U2 |"),
            ["UC-01 A1 is implemented or does not exist"],
        ),
        (
            ("| UC-01 | E1 | U2 |", "| UC-01 | E1 | U9 |"),
            ["UC-01 is Planificado with unknown unit U9", "U2 has no Planificado flow"],
        ),
        (
            ("| U1 | — | — | Primera |", "| U1 | U2 | Diseño | Primera |"),
            ["the unit dependencies have a cycle"],
        ),
        (
            ("| U2 | U1 |", "| U2 | U7 |"),
            ["U2 depends on unknown unit U7"],
        ),
    ],
)
def test_the_e3_plan_covers_each_pending_flow_once_with_acyclic_units(
    repository: Path, change: tuple[str, str], messages: list[str]
) -> None:
    write(repository / PLAN_PATH, PLAN.replace(*change))

    result = check(repository)

    assert result.returncode == 1
    for message in messages:
        assert message in result.stdout


def test_a_pending_rule_or_requirement_needs_a_strategy_in_the_plan(
    repository: Path,
) -> None:
    write(
        repository / "docs/source/requirements/business-rules.md",
        "# Reglas\n\n## 2. Reglas aprobadas sin implementar\n\n| BR-01 | C | Regla |\n",
    )
    write(
        repository / "docs/source/requirements/supplementary-specification.md",
        "# Suplementarios\n\n| SUP-F01 | **Aceptado, sin implementar:** salida |\n",
    )

    result = check(repository)

    assert result.returncode == 1
    assert "BR-01 has no strategy in the plan" in result.stdout
    assert "SUP-F01 has no strategy in the plan" in result.stdout
    write(repository / PLAN_PATH, PLAN + "\nBR-01 y SUP-F01 en U1.\n")
    assert check(repository).returncode == 0


PROPOSED_FLOW = "- **A3. Propuesto** `[estado: ausente; propuesto]`: amplía.\n\n"
CANDIDATE = """# UC-02: Candidato

- **Estado:** candidato (pendiente de aprobación). Implementación: ausente.
- **Verificación:** sin evidencia.

## Flujos alternativos

- **A1. Una alternativa** `[estado: ausente]`: algo.
"""


def add_proposed_flow(repository: Path) -> None:
    use_case = repository / "docs/source/requirements/use-cases/uc-01-enqueue.md"
    use_case.write_text(
        USE_CASE.replace("## Excepciones", PROPOSED_FLOW + "## Excepciones"),
        encoding="utf-8",
    )
    subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(repository), "--write"],
        check=False,
        capture_output=True,
        timeout=60,
    )


def test_a_proposed_flow_is_planned_as_a_candidate(repository: Path) -> None:
    add_proposed_flow(repository)
    assert "UC-01 A3 has no unit" in check(repository).stdout

    write(
        repository / PLAN_PATH,
        PLAN.replace(
            "<!-- e3-coverage:end -->",
            "| UC-01 | A3 | U2 | Planificado | E3 |\n<!-- e3-coverage:end -->",
        ),
    )
    assert "UC-01 A3 awaits approval and must be Candidato" in check(repository).stdout

    write(
        repository / PLAN_PATH,
        PLAN.replace(
            "<!-- e3-coverage:end -->",
            "| UC-01 | A3 | — | Candidato | H5 |\n<!-- e3-coverage:end -->",
        ),
    )
    assert check(repository).returncode == 0


@pytest.mark.parametrize(
    ("row", "message"),
    [
        (
            "| UC-01 | E1 | U2 | Quizá | E3 |",
            "UC-01 has unknown planning state 'Quizá'",
        ),
        (
            "| UC-01 | E1 | U9 | Planificado | E3 |",
            "UC-01 is Planificado with unknown unit U9",
        ),
        ("| UC-01 | E1 | U2 | Futuro | H5 |", "UC-01 is Futuro but names unit U2"),
        (
            "| UC-01 | E1 | — | Futuro | más tarde |",
            "UC-01 is Futuro without a roadmap horizon",
        ),
        (
            "| UC-01 | E1 | — | Futuro | H9 |",
            "UC-01 is Futuro without a roadmap horizon",
        ),
        (
            "| UC-01 | E1 | — | Candidato | H5 |",
            "UC-01 E1 is approved and cannot be Candidato",
        ),
        (
            "| UC-01 | E1 | U2 | Bloqueado | D-1 |",
            "UC-01 is Bloqueado without a pending decision",
        ),
        (
            "| UC-01 | E1 | — | No aplicable | — |",
            "UC-01 is No aplicable without a reason",
        ),
    ],
)
def test_each_planning_state_needs_its_justification(
    repository: Path, row: str, message: str
) -> None:
    write(
        repository / PLAN_PATH,
        PLAN.replace("| UC-01 | E1 | U2 | Planificado | E3 |", row),
    )

    assert message in check(repository).stdout


def test_future_and_blocked_flows_are_valid_with_their_justification(
    repository: Path,
) -> None:
    write(
        repository / GOVERNANCE_PATH,
        GOVERNANCE.replace(
            "<!-- decision-register:end -->",
            "| D-2 | Otra | Requisitos | Pendiente |\n<!-- decision-register:end -->",
        ),
    )
    write(
        repository / "docs/source/requirements/requirements-analysis.md",
        "# Análisis\n\n### D-1. Algo\n\n### D-2. Otra\n",
    )
    plan = PLAN.replace(
        "| UC-01 | Básico, A2 | U1 | Planificado | E3 |",
        "| UC-01 | Básico | U1 | Planificado | E3 |\n| UC-01 | A2 | — | Futuro | H5 |",
    ).replace(
        "| UC-01 | E1 | U2 | Planificado | E3 |",
        "| UC-01 | E1 | U2 | Bloqueado | Depende de D-2 |",
    )
    write(repository / PLAN_PATH, plan)

    result = check(repository)

    assert "UC-01" not in result.stdout.replace("U2 has no Planificado flow", "")
    assert "U2 has no Planificado flow" in result.stdout


def test_a_candidate_use_case_is_planned_as_a_proposal_and_designed_as_a_candidate(
    repository: Path,
) -> None:
    write(
        repository / "docs/source/requirements/use-cases/uc-02-candidate.md", CANDIDATE
    )
    subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(repository), "--write"],
        check=False,
        capture_output=True,
        timeout=60,
    )
    result = check(repository)
    assert "UC-02 A1 has no unit" in result.stdout
    assert "UC-02 Básico has no unit" in result.stdout
    assert "uc-realization lacks UC-02" in result.stdout

    write(
        repository / PLAN_PATH,
        PLAN.replace(
            "<!-- e3-coverage:end -->",
            "| UC-02 | Básico, A1 | — | Candidato | H5 |\n<!-- e3-coverage:end -->",
        ),
    )
    design = DESIGN.replace(
        "<!-- uc-realization:end -->",
        "| UC-02 | Propuesta | Definido |\n<!-- uc-realization:end -->",
    ).replace(
        "<!-- platform-applicability:end -->",
        "| UC-02 | Futura | Futura | Futura | No demostrada | — |\n"
        "<!-- platform-applicability:end -->",
    )
    write(repository / DESIGN_PATH, design)
    assert (
        "UC-02 must be 'Candidato' only if it is a candidate"
        in check(repository).stdout
    )

    write(
        repository / DESIGN_PATH,
        design.replace(
            "| UC-02 | Propuesta | Definido |", "| UC-02 | Propuesta | Candidato |"
        ),
    )
    assert check(repository).returncode == 0


def test_a_proposal_is_not_mixed_with_approved_requirements(repository: Path) -> None:
    write(
        repository / "docs/source/requirements/business-rules.md",
        "# Reglas\n\n## 2. Reglas aprobadas sin implementar\n\n| BR-01 | C | Regla |\n"
        "\n## 5. Reglas propuestas\n\n| BR-01 | C | Regla |\n| BR-02 | C | Otra |\n",
    )
    write(
        repository / "docs/source/requirements/supplementary-specification.md",
        "# Suplementarios\n\n| SUP-F01 | **Aceptado; propuesto:** salida |\n",
    )

    result = check(repository)

    assert "BR-01 is both proposed and approved" in result.stdout
    assert "SUP-F01 is both proposed and accepted" in result.stdout
    assert "BR-02 has no strategy in the plan" in result.stdout


@pytest.mark.parametrize(
    ("row", "message"),
    [
        ("", "D-1 is not registered"),
        (
            "| D-1 | Algo | Requisitos | Aprobada |\n"
            "| D-1 | Algo | Requisitos | Aprobada |",
            "D-1 is registered twice",
        ),
        (
            "| D-1 | Algo | Requisitos | Aprobada |\n"
            "| D-9 | Otra | Requisitos | Aprobada |",
            "D-9 is not a defined decision",
        ),
        ("| D-1 | Algo | Requisitos | Quizá |", "D-1 has unknown state 'Quizá'"),
    ],
)
def test_the_decision_register_lists_each_decision_once_with_a_known_state(
    repository: Path, row: str, message: str
) -> None:
    write(
        repository / GOVERNANCE_PATH,
        GOVERNANCE.replace("| D-1 | Algo | Requisitos | Aprobada |", row),
    )

    result = check(repository)

    assert result.returncode == 1
    assert message in result.stdout


def test_a_missing_decision_register_fails(repository: Path) -> None:
    (repository / GOVERNANCE_PATH).unlink()

    assert "governance.md: missing" in check(repository).stdout


def set_obligation_state(repository: Path, identifier: str, state: str) -> None:
    path = repository / COMPLIANCE_PATH
    lines = path.read_text("utf-8").splitlines()
    for index, line in enumerate(lines):
        if line.startswith(f"| {identifier} |"):
            cells = line.split("|")
            cells[6] = f" {state} "
            lines[index] = "|".join(cells)
    path.write_text("\n".join(lines) + "\n", "utf-8")


@pytest.mark.parametrize(
    ("states", "expected"),
    [
        (["SATISFIED", "SATISFIED"], "SATISFIED"),
        (["SATISFIED", "PARTIAL"], "PARTIAL"),
        (["SATISFIED", "PENDING", "PARTIAL"], "PENDING"),
        (["DEFERRED", "SATISFIED"], "DEFERRED"),
        (["PARTIAL", "NONCOMPLIANT", "PENDING"], "NONCOMPLIANT"),
        (["NOT_APPLICABLE", "SATISFIED"], "SATISFIED"),
        (["NOT_APPLICABLE"], "NOT_APPLICABLE"),
    ],
)
def test_a_scope_takes_the_most_severe_state_of_its_obligations(
    states: list[str], expected: str
) -> None:
    assert load_script().consolidated_state(states) == expected


def test_the_scope_view_is_derived_from_the_obligations(repository: Path) -> None:
    text = (repository / COMPLIANCE_PATH).read_text("utf-8")

    assert "| Identidad | 2 | 2 | 2 | 0 | 0 | 0 | `SATISFIED` |" in text
    assert "| Propósito | 1 | 0 | 0 | 0 | 0 | 0 | `NOT_APPLICABLE` |" in text


def test_a_pending_obligation_makes_its_scope_pending(repository: Path) -> None:
    set_obligation_state(repository, "I100-03", "`PENDING`")

    assert "compliance-scopes is out of date" in check(repository).stdout
    subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(repository), "--write"],
        check=True,
        capture_output=True,
        timeout=60,
    )
    text = (repository / COMPLIANCE_PATH).read_text("utf-8")
    assert "| Identidad | 2 | 2 | 1 | 0 | 0 | 1 | `PENDING` |" in text
    assert check(repository).returncode == 0


def test_an_unknown_compliance_state_fails(repository: Path) -> None:
    set_obligation_state(repository, "I100-02", "`DONE`")

    assert "I100-02 has unknown state" in check(repository).stdout


def test_an_obligation_listed_twice_fails(repository: Path) -> None:
    path = repository / COMPLIANCE_PATH
    text = path.read_text("utf-8")
    row = next(line for line in text.splitlines() if line.startswith("| I100-02 |"))
    path.write_text(text.replace(row, f"{row}\n{row}"), "utf-8")

    assert "I100-02 is listed 2 times" in check(repository).stdout


def test_an_empty_obligation_table_fails(repository: Path) -> None:
    path = repository / COMPLIANCE_PATH
    kept = [
        line
        for line in path.read_text("utf-8").splitlines()
        if not line.startswith("| I100-")
    ]
    path.write_text("\n".join(kept) + "\n", "utf-8")

    assert "compliance-obligations has no obligation" in check(repository).stdout


def test_a_business_rule_defined_twice_fails(repository: Path) -> None:
    rules = repository / "docs/source/requirements/business-rules.md"
    rules.write_text(rules.read_text("utf-8") + "| BR-01 | C | Otra regla |\n", "utf-8")

    result = check(repository)

    assert result.returncode == 1
    assert "business-rules.md: BR-01 defined 2 times" in result.stdout


def test_a_retired_version_of_a_rule_is_not_a_duplicate(repository: Path) -> None:
    rules = repository / "docs/source/requirements/business-rules.md"
    rules.write_text(
        rules.read_text("utf-8")
        + "\n## 4. Reglas retiradas\n\n| BR-01 (versión 1.0) | Antes |\n",
        "utf-8",
    )

    result = check(repository)

    assert result.returncode == 0, result.stdout


def test_a_supplementary_requirement_defined_twice_fails(repository: Path) -> None:
    supplementary = (
        repository / "docs/source/requirements/supplementary-specification.md"
    )
    supplementary.write_text(
        supplementary.read_text("utf-8") + "| SUP-F01 | Otra salida |\n", "utf-8"
    )

    assert "SUP-F01 defined 2 times" in check(repository).stdout


def test_two_specifications_with_the_same_number_fail(repository: Path) -> None:
    specifications = repository / "docs/source/requirements/use-cases"
    write(
        specifications / "uc-01-copy.md",
        (specifications / "uc-01-enqueue.md").read_text("utf-8"),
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
        "uc-*.md"
    ):
        specification.unlink()

    result = check(repository)

    assert result.returncode == 2, result.stdout
    assert "no use case specification (empty population)" in result.stdout


def test_a_missing_use_case_model_is_refused(repository: Path) -> None:
    (repository / "docs/source/requirements/use-case-model.md").unlink()

    result = check(repository)

    assert result.returncode == 2, result.stdout
    assert "use-case-model.md: canonical input missing" in result.stdout


def test_the_refusal_disappears_when_the_population_exists(repository: Path) -> None:
    # Control de anulación: la misma raíz con su especificación vuelve a medir.
    specifications = repository / "docs/source/requirements/use-cases"
    text = (specifications / "uc-01-enqueue.md").read_text("utf-8")
    (specifications / "uc-01-enqueue.md").unlink()
    assert check(repository).returncode == 2

    write(specifications / "uc-01-enqueue.md", text)

    assert check(repository).returncode == 0


def test_fr_are_derived_only_from_steps_of_the_system(repository: Path) -> None:
    catalog = (repository / FUNCTIONAL_PATH).read_text("utf-8")

    assert "| FR-01.2 | UC-01 paso 2 | El sistema valida la URL \\| sin errores." in (
        catalog
    )
    assert "| FR-01.3 | UC-01 paso 3 | Durante la extracción, el worker" in catalog
    assert "FR-01.1" not in catalog
    assert "Pasos de flujos básicos: **3**" in catalog


def test_a_cited_fr_must_exist(repository: Path) -> None:
    write(repository / "docs/source/notes.md", "Ver FR-01.2 y FR-01.3.\n")

    assert check(repository).returncode == 0


def test_an_outdated_fr_catalog_fails_until_it_is_regenerated(
    repository: Path,
) -> None:
    use_case = repository / "docs/source/requirements/use-cases/uc-01-enqueue.md"
    use_case.write_text(
        USE_CASE.replace("El sistema valida la URL", "El sistema normaliza la URL"),
        encoding="utf-8",
    )

    result = check(repository)

    assert result.returncode == 1
    assert "functional-requirements is out of date" in result.stdout
    subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(repository), "--write"],
        check=True,
        capture_output=True,
        timeout=60,
    )
    assert check(repository).returncode == 0
    assert "normaliza" in (repository / FUNCTIONAL_PATH).read_text("utf-8")


def test_a_fr_catalog_without_markers_fails(repository: Path) -> None:
    write(repository / FUNCTIONAL_PATH, "# FR\n")

    result = check(repository)

    assert result.returncode == 1
    assert "missing functional-requirements markers" in result.stdout


def write_traceability(
    root: Path, capabilities: str = "| C01 | Encolar | UC-01 |"
) -> None:
    write(
        root / "docs/source/requirements/business-requirements.md",
        "# BReq\n\n| BReq-01 | Encolar | UC-01 |\n",
    )
    write(
        root / "docs/source/analysis/processes.md", "# P\n\n| P1 | Obtener | UC-01 |\n"
    )
    write(root / "docs/source/analysis/capabilities.md", f"# C\n\n{capabilities}\n")
    write(
        root / "docs/source/requirements/traceability.md",
        "# T\n\n<!-- traceability-matrix:start -->\n<!-- traceability-matrix:end -->\n",
    )
    subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(root), "--write"],
        check=False,
        capture_output=True,
        timeout=60,
    )


def test_the_traceability_matrix_relates_each_use_case(repository: Path) -> None:
    write_traceability(repository)

    matrix = (repository / "docs/source/requirements/traceability.md").read_text(
        "utf-8"
    )
    assert check(repository).returncode == 0
    assert "| UC-01 | aceptado | BReq-01 | P1 | C01 | 2 | 1 | 2 | 1 |" in matrix


def test_ranges_of_use_cases_count_as_relations() -> None:
    module = load_script()

    assert module.use_cases_in("UC-33 a UC-35; UC-41") == {
        "UC-33",
        "UC-34",
        "UC-35",
        "UC-41",
    }


def test_a_use_case_without_capability_fails(repository: Path) -> None:
    write_traceability(repository, capabilities="| C01 | Otra cosa | UC-02 |")

    result = check(repository)

    assert result.returncode == 1
    assert "UC-01 has no capability" in result.stdout


def test_an_outdated_traceability_matrix_fails(repository: Path) -> None:
    write_traceability(repository)
    write(
        repository / "docs/source/requirements/business-requirements.md",
        "# BReq\n\n| BReq-01 | Encolar | UC-01 |\n| BReq-02 | Más | UC-01 |\n",
    )

    result = check(repository)

    assert result.returncode == 1
    assert "traceability-matrix is out of date" in result.stdout
