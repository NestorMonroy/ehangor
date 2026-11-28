"""Verificador de la matriz de cumplimiento (instrucciones 1.2.0, §82, y 1.2.1, §96).

Cada prueba trabaja sobre una matriz mínima en una carpeta temporal, con la
raíz documental vigente (`docs/source`) y con la raíz objetivo (`doc`), para
demostrar que el verificador no depende de una ruta fija (§91).
"""

import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

import pytest

from tools.governance import check_compliance, compliance_criteria

ROOT = Path(__file__).resolve().parents[3]
MODULE = "tools.governance.check_compliance"
MATRIX = """# Cumplimiento

<!-- compliance-scopes:start -->
<!-- compliance-scopes:end -->

<!-- compliance-metrics:start -->
<!-- compliance-metrics:end -->

<!-- compliance-population:start -->
| Instrucción | Apartados | Fuente |
|---|---|---|
| 1.0.0 | 3 | Prueba |
<!-- compliance-population:end -->

<!-- compliance-obligations:start -->
| Id | Procedencia | Tipo | Obligación | Ámbito | Estado | Evidencia | Pendiente |
|---|---|---|---|---|---|---|---|
| I100-01 | 1.0.0, §1 | Apartado | Objetivo | Propósito | `NOT_APPLICABLE` | — | — |
| I100-02 | 1.0.0, §2 | Obligación | Identidad | Identidad | `SATISFIED` | ADR | — |
| I100-03 | 1.0.0, §3 | Obligación | Nombre | Identidad | `SATISFIED` | ADR | — |
<!-- compliance-obligations:end -->
"""


@dataclass(frozen=True)
class Repository:
    root: Path
    documentation: str

    @property
    def matrix(self) -> Path:
        return (
            self.root
            / self.documentation
            / "project-management"
            / "compliance-matrix.md"
        )


def run(repository: Repository, *options: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [
            sys.executable,
            "-m",
            MODULE,
            "--root",
            str(repository.root),
            "--documentation-root",
            repository.documentation,
            *options,
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
        timeout=60,
    )


@pytest.fixture(params=["docs/source", "doc"])
def repository(tmp_path: Path, request: pytest.FixtureRequest) -> Repository:
    repository = Repository(tmp_path, request.param)
    repository.matrix.parent.mkdir(parents=True)
    repository.matrix.write_text(MATRIX, encoding="utf-8")
    written = run(repository, "--write")
    assert written.returncode == 0, written.stdout
    return repository


def set_cell(repository: Repository, identifier: str, column: int, value: str) -> None:
    lines = repository.matrix.read_text("utf-8").splitlines()
    for index, line in enumerate(lines):
        if line.startswith(f"| {identifier} |"):
            cells = line.split("|")
            cells[column + 1] = f" {value} "
            lines[index] = "|".join(cells)
    repository.matrix.write_text("\n".join(lines) + "\n", "utf-8")


def set_obligation_state(repository: Repository, identifier: str, state: str) -> None:
    set_cell(repository, identifier, 5, state)


def set_population(repository: Repository, sections: int) -> None:
    text = repository.matrix.read_text("utf-8")
    repository.matrix.write_text(
        re.sub(r"\| 1\.0\.0 \| \d+ \|", f"| 1.0.0 | {sections} |", text), "utf-8"
    )


def add_row(repository: Repository, row: str) -> None:
    text = repository.matrix.read_text("utf-8")
    end = "<!-- compliance-obligations:end -->"
    repository.matrix.write_text(text.replace(end, f"{row}\n{end}"), "utf-8")


def test_a_coherent_matrix_passes(repository: Repository) -> None:
    result = run(repository)

    assert result.returncode == 0, result.stdout
    assert "obligations: 3; applicable: 2" in result.stdout
    assert result.stdout.strip().endswith("compliance matrix: OK")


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
    assert check_compliance.consolidated_state(states) == expected


def test_the_scope_view_is_derived_from_the_obligations(
    repository: Repository,
) -> None:
    text = repository.matrix.read_text("utf-8")

    assert "| Identidad | 2 | 2 | 2 | 0 | 0 | 0 | `SATISFIED` |" in text
    assert "| Propósito | 1 | 0 | 0 | 0 | 0 | 0 | `NOT_APPLICABLE` |" in text


def test_a_pending_obligation_makes_its_scope_pending(repository: Repository) -> None:
    set_obligation_state(repository, "I100-03", "`PENDING`")
    set_cell(repository, "I100-03", 7, "Bloqueo real: falta algo")

    assert "compliance-scopes is out of date" in run(repository).stdout
    assert run(repository, "--write").returncode == 0
    text = repository.matrix.read_text("utf-8")
    assert "| Identidad | 2 | 2 | 1 | 0 | 0 | 1 | `PENDING` |" in text
    assert run(repository).returncode == 0


def test_a_scope_edited_by_hand_as_satisfied_fails(repository: Repository) -> None:
    set_obligation_state(repository, "I100-03", "`NONCOMPLIANT`")
    set_cell(repository, "I100-03", 7, "Acción correctiva: corregir")
    run(repository, "--write")
    text = repository.matrix.read_text("utf-8")
    repository.matrix.write_text(
        text.replace("| `NONCOMPLIANT` |\n", "| `SATISFIED` |\n", 1), "utf-8"
    )

    result = run(repository)

    assert result.returncode == 1
    assert "compliance-scopes is out of date" in result.stdout


def test_an_unknown_compliance_state_fails(repository: Repository) -> None:
    set_obligation_state(repository, "I100-02", "`DONE`")

    result = run(repository)

    assert result.returncode == 1
    assert "I100-02 has unknown state" in result.stdout


def test_an_unknown_obligation_type_fails(repository: Repository) -> None:
    set_cell(repository, "I100-02", 2, "Deseo")

    assert "I100-02 has unknown type 'Deseo'" in run(repository).stdout


def test_an_obligation_listed_twice_fails(repository: Repository) -> None:
    text = repository.matrix.read_text("utf-8")
    row = next(line for line in text.splitlines() if line.startswith("| I100-02 |"))
    repository.matrix.write_text(text.replace(row, f"{row}\n{row}"), "utf-8")

    result = run(repository)

    assert result.returncode == 1
    assert "I100-02 is listed 2 times" in result.stdout


def test_a_missing_section_is_a_missing_obligation(repository: Repository) -> None:
    add_row(
        repository,
        "| I100-05 | 1.0.0, §5 | Obligación | Otra | Identidad | `SATISFIED` "
        "| ADR | — |",
    )

    result = run(repository)

    assert result.returncode == 1
    assert "I100-04 is missing" in result.stdout


def test_a_divided_section_is_not_a_missing_obligation(repository: Repository) -> None:
    add_row(
        repository,
        "| I100-04a | 1.0.0, §4 | Obligación | Parte | Identidad | `SATISFIED` "
        "| ADR | — |",
    )
    add_row(
        repository,
        "| I100-04b | 1.0.0, §4 | Restricción | Parte | Identidad | `PARTIAL` "
        "| ADR | Pendiente de instrucciones anteriores: resto |",
    )
    set_population(repository, 4)
    run(repository, "--write")

    assert run(repository).returncode == 0


def test_an_identifier_that_contradicts_its_provenance_fails(
    repository: Repository,
) -> None:
    set_cell(repository, "I100-03", 1, "1.1.0, §3")

    result = run(repository)

    assert result.returncode == 1
    assert "I100-03 does not match its provenance" in result.stdout


def test_a_section_heading_cannot_be_satisfied(repository: Repository) -> None:
    set_obligation_state(repository, "I100-01", "`SATISFIED`")
    set_cell(repository, "I100-01", 6, "Documento")

    result = run(repository)

    assert result.returncode == 1
    assert "I100-01 is a Apartado and must be NOT_APPLICABLE" in result.stdout


@pytest.mark.parametrize("state", ["`SATISFIED`", "`PARTIAL`", "`NONCOMPLIANT`"])
def test_a_verdict_without_evidence_fails(repository: Repository, state: str) -> None:
    set_obligation_state(repository, "I100-02", state)
    set_cell(repository, "I100-02", 6, "—")

    result = run(repository)

    assert result.returncode == 1
    assert "without evidence" in result.stdout


def test_a_row_with_another_number_of_columns_fails(repository: Repository) -> None:
    add_row(repository, "| I100-04 | 1.0.0, §4 | Obligación | Corta |")

    assert "I100-04 has 4 columns" in run(repository).stdout


def test_an_empty_obligation_table_is_refused(repository: Repository) -> None:
    kept = [
        line
        for line in repository.matrix.read_text("utf-8").splitlines()
        if not line.startswith("| I100-")
    ]
    repository.matrix.write_text("\n".join(kept) + "\n", "utf-8")

    result = run(repository)

    assert result.returncode == 2
    assert "compliance-obligations has no obligation" in result.stdout
    assert "REFUSED" in result.stdout


def test_a_missing_matrix_is_refused(repository: Repository) -> None:
    repository.matrix.unlink()

    result = run(repository)

    assert result.returncode == 2
    assert "canonical input missing" in result.stdout


def test_missing_markers_fail(repository: Repository) -> None:
    text = repository.matrix.read_text("utf-8")
    repository.matrix.write_text(
        text.replace("<!-- compliance-obligations:start -->", ""), "utf-8"
    )

    result = run(repository)

    assert result.returncode == 1
    assert "missing compliance-obligations markers" in result.stdout


def test_another_documentation_root_is_refused_not_passed(
    repository: Repository,
) -> None:
    other = "doc" if repository.documentation == "docs/source" else "docs/source"

    result = run(Repository(repository.root, other))

    assert result.returncode == 2


def test_a_section_in_the_correspondence_table_is_not_missing(
    repository: Repository,
) -> None:
    add_row(
        repository,
        "| I100-05 | 1.0.0, §5 | Obligación | Otra | Identidad | `SATISFIED` "
        "| ADR | — |",
    )
    text = repository.matrix.read_text("utf-8")
    repository.matrix.write_text(
        text
        + "\n| Apartado | Procedencia | Título | Tratamiento | Obligaciones |\n"
        + "|---|---|---|---|---|\n"
        + "| I100-04 | 1.0.0, §4 | Contexto | Sin obligación propia: contexto "
        + "| I100-03 |\n",
        encoding="utf-8",
    )
    set_population(repository, 5)

    result = run(repository, "--write")

    assert result.returncode == 0, result.stdout


# Instrucción 1.2.1, §96: poblaciones, clasificación, correspondencia, cambios
# autorizados, criterios y métricas. Cada regla tiene una prueba que la hace
# fallar con una matriz mínima incorrecta; su anulación se demostró quitando la
# regla del verificador (registro en la matriz y en el modelo de verificación).


def append(repository: Repository, text: str) -> None:
    with repository.matrix.open("a", encoding="utf-8") as stream:
        stream.write(text)


CHANGES = """
<!-- compliance-changes:start -->
| Id | Tipo | Afecta | Procedencia | Autoridad | Alcance | Desde | Hasta | Evidencia |
|---|---|---|---|---|---|---|---|---|
{rows}
<!-- compliance-changes:end -->
"""
CRITERIA = """
<!-- compliance-criteria:start -->
| Criterio | Condición | Estado | Evidencia | Pendiente |
|---|---|---|---|---|
{rows}
<!-- compliance-criteria:end -->
"""


def add_change(repository: Repository, kind: str, since: str, until: str) -> None:
    append(
        repository,
        CHANGES.format(
            rows=f"| AC-01 | {kind} | I100-03 | 1.0.1, §6 | El Responsable "
            f"| Agentes | {since} | {until} | Texto |"
        ),
    )
    set_cell(repository, "I100-03", 6, "ADR; AC-01")


def add_criteria(repository: Repository, *rows: str) -> None:
    append(repository, CRITERIA.format(rows="\n".join(rows)))


def problems(repository: Repository) -> str:
    result = run(repository)
    assert result.returncode == 1, result.stdout
    return result.stdout


def test_a_trailing_missing_section_is_an_incomplete_population(
    repository: Repository,
) -> None:
    set_population(repository, 4)

    assert "covers 3 sections, 4 declared (incomplete population)" in problems(
        repository
    )


def test_an_instruction_without_declared_population_fails(
    repository: Repository,
) -> None:
    add_row(
        repository,
        "| I110-01 | 1.1.0, §1 | Obligación | Otra | Identidad | `SATISFIED` "
        "| ADR | — |",
    )

    assert "instruction 1.1.0 has no declared population" in problems(repository)


def test_a_declared_instruction_without_obligations_fails(
    repository: Repository,
) -> None:
    text = repository.matrix.read_text("utf-8")
    repository.matrix.write_text(
        text.replace(
            "| 1.0.0 | 3 | Prueba |", "| 1.0.0 | 3 | Prueba |\n| 1.2.1 | 9 | X |"
        ),
        "utf-8",
    )

    assert "instruction 1.2.1 has no obligation" in problems(repository)


def test_missing_population_markers_fail(repository: Repository) -> None:
    text = repository.matrix.read_text("utf-8")
    repository.matrix.write_text(
        text.replace("<!-- compliance-population:start -->", ""), "utf-8"
    )

    assert "missing compliance-population markers" in problems(repository)


@pytest.mark.parametrize(
    ("state", "pending", "message"),
    [
        ("`NOT_VERIFIED`", "No comprobable", "without a §92 class"),
        ("`NOT_VERIFIED`", "Actividad no realizada: x", "without a §92 class"),
        ("`PARTIAL`", "Falta algo", "without a §95 class"),
        ("`PENDING`", "—", "without a §95 class"),
        ("`DEFERRED`", "Bloqueo real: x", "without «Diferida deliberadamente»"),
        ("`NONCOMPLIANT`", "Bloqueo real: x", "without «Acción correctiva:»"),
    ],
)
def test_an_unsatisfied_obligation_classifies_what_is_missing(
    repository: Repository, state: str, pending: str, message: str
) -> None:
    set_obligation_state(repository, "I100-03", state)
    set_cell(repository, "I100-03", 7, pending)

    assert f"I100-03 is {state.strip('`')} {message}" in problems(repository)


@pytest.mark.parametrize(
    ("state", "pending"),
    [
        ("`NOT_VERIFIED`", "Evidencia perdida: la respuesta no se versionó"),
        ("`PARTIAL`", "Decisión del Responsable: aprobar"),
        ("`DEFERRED`", "Diferida deliberadamente: campaña final"),
        ("`NONCOMPLIANT`", "Acción correctiva: ninguna posible"),
    ],
)
def test_a_classified_obligation_passes(
    repository: Repository, state: str, pending: str
) -> None:
    set_obligation_state(repository, "I100-03", state)
    set_cell(repository, "I100-03", 7, pending)

    assert run(repository, "--write").returncode == 0


def test_a_correspondence_to_a_missing_obligation_fails(
    repository: Repository,
) -> None:
    append(
        repository,
        "\n| Apartado | Procedencia | Título | Tratamiento | Obligaciones |\n"
        "|---|---|---|---|---|\n"
        "| I100-04 | 1.0.0, §4 | Otro | Reiterada | I100-09 |\n",
    )
    set_population(repository, 4)

    assert "correspondence I100-04 refers to missing I100-09" in problems(repository)


def test_an_unknown_correspondence_treatment_fails(repository: Repository) -> None:
    append(
        repository,
        "\n| Apartado | Procedencia | Título | Tratamiento | Obligaciones |\n"
        "|---|---|---|---|---|\n"
        "| I100-04 | 1.0.0, §4 | Otro | Repetida | I100-03 |\n",
    )
    set_population(repository, 4)

    assert "unknown treatment 'Repetida'" in problems(repository)


def test_an_exception_covering_the_execution_passes_and_is_reported(
    repository: Repository,
) -> None:
    add_change(repository, "Excepción", "1.0.0", "1.0.0")

    assert run(repository, "--write").returncode == 0
    text = repository.matrix.read_text("utf-8")
    assert "| Exceptuada en su ejecución | 1 | 1 |" in text
    assert "| Vigente sin cambios | 2 | 1 |" in text


@pytest.mark.parametrize(
    ("kind", "state"),
    [
        ("Sustitución", "`NONCOMPLIANT`"),
        ("Sustitución", "`PENDING`"),
        ("Excepción", "`NONCOMPLIANT`"),
        ("Modificación", "`NOT_APPLICABLE`"),
    ],
)
def test_a_verdict_that_contradicts_a_covering_change_fails(
    repository: Repository, kind: str, state: str
) -> None:
    add_change(repository, kind, "1.0.0", "—")
    set_obligation_state(repository, "I100-03", state)
    set_cell(repository, "I100-03", 7, "Bloqueo real: Acción correctiva: x")

    assert f"I100-03 is {state.strip('`')} but AC-01 ({kind}) covers" in problems(
        repository
    )


def test_a_later_substitution_keeps_the_historical_verdict(
    repository: Repository,
) -> None:
    add_change(repository, "Sustitución", "1.2.1", "—")
    set_obligation_state(repository, "I100-03", "`NONCOMPLIANT`")
    set_cell(repository, "I100-03", 7, "Acción correctiva: ninguna posible")

    assert run(repository, "--write").returncode == 0
    text = repository.matrix.read_text("utf-8")
    assert "| Cambiada después de su ejecución | 1 | 0 | 0 | 0 | 0 | 0 | 1 |" in text


def test_an_obligation_citing_a_missing_change_fails(repository: Repository) -> None:
    set_cell(repository, "I100-02", 6, "ADR; excepción AC-07")

    assert "I100-02 cites AC-07, which is not a registered change" in problems(
        repository
    )


def test_an_affected_obligation_must_cite_its_change(repository: Repository) -> None:
    add_change(repository, "Excepción", "1.0.0", "1.0.0")
    set_cell(repository, "I100-03", 6, "ADR")

    assert "I100-03 is affected by AC-01 but does not cite it" in problems(repository)


@pytest.mark.parametrize(
    ("row", "message"),
    [
        (
            "| AC-02 | Excepción | I100-09 | 1.0.1 | R | A | 1.0.0 | — | T |",
            "AC-02 affects I100-09, which is not an obligation",
        ),
        (
            "| AC-02 | Derogación | I100-02 | 1.0.1 | R | A | 1.0.0 | — | T |",
            "AC-02 has unknown change type 'Derogación'",
        ),
        (
            "| AC-02 | Excepción | I100-02 | 1.0.1 | R | A | 1.2.0 | 1.1.0 | T |",
            "AC-02 ends before it starts",
        ),
        (
            "| AC-02 | Excepción | I100-02 | 1.0.1 | R | A | pronto | — | T |",
            "AC-02 has an invalid «Desde»",
        ),
        (
            "| AC-02 | Excepción | I100-02 | — | R | A | 1.0.0 | — | T |",
            "AC-02 has no provenance",
        ),
        (
            "| AC-02 | Excepción | I100-02 | 1.0.1 | R | A | 1.0.0 | — | — |",
            "AC-02 has no evidence",
        ),
        (
            "| AC-2 | Excepción | I100-02 | 1.0.1 | R | A | 1.0.0 | — | T |",
            "invalid change id",
        ),
    ],
)
def test_an_invalid_authorized_change_fails(
    repository: Repository, row: str, message: str
) -> None:
    append(repository, CHANGES.format(rows=row))
    set_cell(repository, "I100-02", 6, "ADR; AC-02; AC-2")

    assert message in problems(repository)


def test_a_change_listed_twice_fails(repository: Repository) -> None:
    row = "| AC-01 | Excepción | I100-03 | 1.0.1 | R | A | 1.0.0 | — | T |"
    append(repository, CHANGES.format(rows=f"{row}\n{row}"))
    set_cell(repository, "I100-03", 6, "ADR; AC-01")

    assert "change AC-01 is listed 2 times" in problems(repository)


@pytest.mark.parametrize(
    ("states", "expected"),
    [
        (["SATISFIED", "SATISFIED"], "SATISFIED"),
        (["SATISFIED", "PENDING"], "PARTIAL"),
        (["SATISFIED", "NOT_VERIFIED"], "PARTIAL"),
        (["PARTIAL", "PENDING"], "PARTIAL"),
        (["SATISFIED", "DEFERRED"], "DEFERRED"),
        (["PENDING", "NOT_VERIFIED"], "PENDING"),
        (["SATISFIED", "NONCOMPLIANT"], "NONCOMPLIANT"),
        (["NOT_APPLICABLE", "SATISFIED"], "SATISFIED"),
        (["NOT_APPLICABLE"], "NOT_APPLICABLE"),
    ],
)
def test_an_obligation_consolidates_its_criteria(
    states: list[str], expected: str
) -> None:
    assert compliance_criteria.obligation_state(states) == expected


SATISFIED_CRITERION = "| I100-03.1 | Una parte | `SATISFIED` | ADR | — |"
PENDING_CRITERION = (
    "| I100-03.2 | Otra parte | `PENDING` | — | Pendiente de instrucciones "
    "anteriores: falta |"
)


def test_criteria_consistent_with_their_obligation_pass(
    repository: Repository,
) -> None:
    add_criteria(repository, SATISFIED_CRITERION, PENDING_CRITERION)
    set_obligation_state(repository, "I100-03", "`PARTIAL`")
    set_cell(repository, "I100-03", 7, "Pendiente de instrucciones anteriores: x")

    assert run(repository, "--write").returncode == 0
    text = repository.matrix.read_text("utf-8")
    assert "| Explícitos (1 obligaciones) | 2 | 1 | 0 | 1 |" in text


def test_an_obligation_hiding_a_pending_criterion_fails(
    repository: Repository,
) -> None:
    add_criteria(repository, SATISFIED_CRITERION, PENDING_CRITERION)

    assert "I100-03 is SATISFIED but its criteria consolidate to PARTIAL" in problems(
        repository
    )


@pytest.mark.parametrize(
    ("row", "message"),
    [
        (
            "| I100-09.1 | X | `SATISFIED` | ADR | — |",
            "I100-09.1 belongs to no obligation",
        ),
        ("| I100-03.2 | X | `SATISFIED` | ADR | — |", "not numbered 1..n"),
        (
            "| I100-03.1 | X | `SATISFIED` | — | — |",
            "I100-03.1 is SATISFIED without evidence",
        ),
        (
            "| I100-03.1 | X | `PENDING` | — | Falta |",
            "I100-03.1 is PENDING without a §95",
        ),
        ("| I100-03.1 | X | `HECHO` | ADR | — |", "I100-03.1 has unknown state"),
        ("| I100-03-1 | X | `SATISFIED` | ADR | — |", "invalid criterion id"),
    ],
)
def test_an_inconsistent_criterion_fails(
    repository: Repository, row: str, message: str
) -> None:
    add_criteria(repository, row)

    assert message in problems(repository)


def test_a_criterion_listed_twice_fails(repository: Repository) -> None:
    add_criteria(repository, SATISFIED_CRITERION, SATISFIED_CRITERION)

    assert "I100-03 lists a criterion twice" in problems(repository)


def test_metrics_edited_by_hand_fail(repository: Repository) -> None:
    text = repository.matrix.read_text("utf-8")
    repository.matrix.write_text(
        text.replace("| Total | 3 | 2 |", "| Total | 3 | 3 |", 1), "utf-8"
    )

    assert "compliance-metrics is out of date" in problems(repository)


def test_the_published_matrix_is_coherent() -> None:
    result = subprocess.run(
        [sys.executable, "-m", MODULE, "--root", str(ROOT)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
        timeout=60,
    )

    assert result.returncode == 0, result.stdout
