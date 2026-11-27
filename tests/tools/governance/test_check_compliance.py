"""Verificador de la matriz de cumplimiento (instrucción 1.2.0, §82).

Cada prueba trabaja sobre una matriz mínima en una carpeta temporal, con la
raíz documental vigente (`docs/source`) y con la raíz objetivo (`doc`), para
demostrar que el verificador no depende de una ruta fija (§91).
"""

import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

import pytest

from tools.governance import check_compliance

ROOT = Path(__file__).resolve().parents[3]
MODULE = "tools.governance.check_compliance"
MATRIX = """# Cumplimiento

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

    assert "compliance-scopes is out of date" in run(repository).stdout
    assert run(repository, "--write").returncode == 0
    text = repository.matrix.read_text("utf-8")
    assert "| Identidad | 2 | 2 | 1 | 0 | 0 | 1 | `PENDING` |" in text
    assert run(repository).returncode == 0


def test_a_scope_edited_by_hand_as_satisfied_fails(repository: Repository) -> None:
    set_obligation_state(repository, "I100-03", "`NONCOMPLIANT`")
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
        "| ADR | Resto |",
    )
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
        + "| I100-04 | 1.0.0, §4 | Contexto | Sin obligación propia | I100-03 |\n",
        encoding="utf-8",
    )

    result = run(repository, "--write")

    assert result.returncode == 0, result.stdout
