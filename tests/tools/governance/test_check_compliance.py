"""Verificador de la matriz de cumplimiento (instrucciones 1.2.0, §82, y 1.2.1, §96).

Cada prueba trabaja sobre una matriz mínima en una carpeta temporal, con la
raíz documental anterior (`docs/source`) y con la vigente desde la 1.3.0
(`doc`), para demostrar que el verificador no depende de una ruta fija (§91).

Hasta la 1.4.0 la matriz mínima estaba en Markdown; la lectura de Markdown se
retiró (§130) y los mismos casos, con las mismas expectativas, trabajan sobre
una matriz RST (``list-table`` entre comentarios de marca). Dos casos eran
propios de las tablas con barras (una fila con menos celdas y un separador
incompleto): en RST una tabla no uniforme no se puede interpretar y se rehúsa,
lo que comprueba ``test_a_non_uniform_obligation_table_is_refused``.
"""

import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

import pytest

from tools.documentation.source_documents import read_document
from tools.governance import (
    check_compliance,
    compliance_criteria,
    compliance_noncompliance,
)

ROOT = Path(__file__).resolve().parents[3]
MODULE = "tools.governance.check_compliance"


def row(*cells: str) -> str:
    """Fila de una ``list-table``."""
    first, *rest = cells
    return f"   * - {first}\n" + "".join(f"     - {cell}\n" for cell in rest)


def table(header: tuple[str, ...], *rows: str) -> str:
    """``list-table`` con una fila de encabezado."""
    return ".. list-table::\n   :header-rows: 1\n\n" + row(*header) + "".join(rows)


def region(name: str, content: str = "") -> str:
    """Sección generada o leída entre sus marcas."""
    body = f"{content}\n" if content else ""
    return f".. {name}:start\n\n{body}.. {name}:end\n"


OBLIGATION_HEADER = (
    *("Id", "Procedencia", "Tipo", "Obligación", "Ámbito", "Estado"),
    *("Evidencia", "Pendiente"),
)
OBLIGATIONS_END = "\n.. compliance-obligations:end"


def obligation(
    identifier: str,
    provenance: str,
    kind: str,
    text: str,
    scope: str,
    state: str,
    evidence: str = "ADR",
    pending: str = "—",
) -> str:
    """Fila de la tabla de obligaciones."""
    return row(identifier, provenance, kind, text, scope, state, evidence, pending)


MATRIX = "\n".join(
    [
        "============\nCumplimiento\n============\n",
        region("compliance-scopes"),
        region("compliance-metrics"),
        region(
            "compliance-population",
            table(("Instrucción", "Apartados", "Fuente"), row("1.0.0", "3", "Prueba")),
        ),
        region(
            "compliance-obligations",
            table(
                OBLIGATION_HEADER,
                obligation(
                    *("I100-01", "1.0.0, §1", "Apartado", "Objetivo", "Propósito"),
                    "``NOT_APPLICABLE``",
                    "—",
                ),
                obligation(
                    *("I100-02", "1.0.0, §2", "Obligación", "Identidad", "Identidad"),
                    "``SATISFIED``",
                ),
                obligation(
                    *("I100-03", "1.0.0, §3", "Obligación", "Nombre", "Identidad"),
                    "``SATISFIED``",
                ),
            ),
        ),
    ]
)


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
            / "compliance-matrix.rst"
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


def obligations_region(text: str) -> tuple[int, int]:
    """Posiciones de inicio y fin de la sección de obligaciones."""
    start = text.index(".. compliance-obligations:start")
    return start, text.index(".. compliance-obligations:end", start)


def set_cell(repository: Repository, identifier: str, column: int, value: str) -> None:
    """Cambia una celda de la fila de una obligación (columna desde 0)."""
    text = repository.matrix.read_text("utf-8")
    start, end = obligations_region(text)
    lines = text[start:end].split("\n")
    first = lines.index(f"   * - {identifier}")
    lines[first + column] = f"     - {value}"
    repository.matrix.write_text(text[:start] + "\n".join(lines) + text[end:], "utf-8")


def set_obligation_state(repository: Repository, identifier: str, state: str) -> None:
    set_cell(repository, identifier, 5, state)


def set_population(repository: Repository, sections: int) -> None:
    text = repository.matrix.read_text("utf-8")
    repository.matrix.write_text(
        re.sub(r"(   \* - 1\.0\.0\n     - )\d+\n", rf"\g<1>{sections}\n", text),
        "utf-8",
    )


def add_row(repository: Repository, text: str) -> None:
    """Añade una fila al final de la tabla de obligaciones."""
    matrix = repository.matrix.read_text("utf-8")
    repository.matrix.write_text(
        matrix.replace("\n" + OBLIGATIONS_END, "\n" + text + OBLIGATIONS_END, 1),
        "utf-8",
    )


def has_row(repository: Repository, *cells: str) -> bool:
    """La matriz tiene una fila que empieza por esas celdas (texto sin marcas)."""
    structure = read_document(repository.matrix)
    return any(
        found[: len(cells)] == list(cells)
        for t in structure.tables
        for found in t.cells()
    )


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
    assert has_row(repository, "Identidad", "2", "2", "2", "0", "0", "0", "SATISFIED")
    assert has_row(
        repository, "Propósito", "1", "0", "0", "0", "0", "0", "NOT_APPLICABLE"
    )


def test_a_pending_obligation_makes_its_scope_pending(repository: Repository) -> None:
    set_obligation_state(repository, "I100-03", "``PENDING``")
    set_cell(repository, "I100-03", 7, "Bloqueo real: falta algo")

    assert "compliance-scopes is out of date" in run(repository).stdout
    assert run(repository, "--write").returncode == 0
    assert has_row(repository, "Identidad", "2", "2", "1", "0", "0", "1", "PENDING")
    assert run(repository).returncode == 0


def test_a_scope_edited_by_hand_as_satisfied_fails(repository: Repository) -> None:
    set_obligation_state(repository, "I100-03", "``NONCOMPLIANT``")
    append(repository, noncompliance(noncompliance_row()))
    set_cell(repository, "I100-03", 7, "Acción correctiva: corregir")
    run(repository, "--write")
    text = repository.matrix.read_text("utf-8")
    repository.matrix.write_text(
        text.replace("     - ``NONCOMPLIANT``\n", "     - ``SATISFIED``\n", 1),
        "utf-8",
    )

    result = run(repository)

    assert result.returncode == 1
    assert "compliance-scopes is out of date" in result.stdout


def test_an_unknown_compliance_state_fails(repository: Repository) -> None:
    set_obligation_state(repository, "I100-02", "``DONE``")

    result = run(repository)

    assert result.returncode == 1
    assert "I100-02 has unknown state" in result.stdout


def test_an_unknown_obligation_type_fails(repository: Repository) -> None:
    set_cell(repository, "I100-02", 2, "Deseo")

    assert "I100-02 has unknown type 'Deseo'" in run(repository).stdout


def test_an_obligation_listed_twice_fails(repository: Repository) -> None:
    add_row(
        repository,
        obligation(
            *("I100-02", "1.0.0, §2", "Obligación", "Identidad", "Identidad"),
            "``SATISFIED``",
        ),
    )

    result = run(repository)

    assert result.returncode == 1
    assert "I100-02 is listed 2 times" in result.stdout


def test_a_missing_section_is_a_missing_obligation(repository: Repository) -> None:
    add_row(
        repository,
        obligation(
            "I100-05", "1.0.0, §5", "Obligación", "Otra", "Identidad", "``SATISFIED``"
        ),
    )

    result = run(repository)

    assert result.returncode == 1
    assert "I100-04 is missing" in result.stdout


def test_a_divided_section_is_not_a_missing_obligation(repository: Repository) -> None:
    add_row(
        repository,
        obligation(
            "I100-04a", "1.0.0, §4", "Obligación", "Parte", "Identidad", "``SATISFIED``"
        ),
    )
    add_row(
        repository,
        obligation(
            *("I100-04b", "1.0.0, §4", "Restricción", "Parte", "Identidad"),
            "``PARTIAL``",
            "ADR",
            "Pendiente de instrucciones anteriores: resto",
        ),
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
    set_obligation_state(repository, "I100-01", "``SATISFIED``")
    set_cell(repository, "I100-01", 6, "Documento")

    result = run(repository)

    assert result.returncode == 1
    assert "I100-01 is a Apartado and must be NOT_APPLICABLE" in result.stdout


@pytest.mark.parametrize("state", ["``SATISFIED``", "``PARTIAL``", "``NONCOMPLIANT``"])
def test_a_verdict_without_evidence_fails(repository: Repository, state: str) -> None:
    set_obligation_state(repository, "I100-02", state)
    set_cell(repository, "I100-02", 6, "—")

    result = run(repository)

    assert result.returncode == 1
    assert "without evidence" in result.stdout


def test_an_empty_obligation_table_is_refused(repository: Repository) -> None:
    text = repository.matrix.read_text("utf-8")
    start, end = obligations_region(text)
    repository.matrix.write_text(
        text[:start] + ".. compliance-obligations:start\n\n" + text[end:], "utf-8"
    )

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
        text.replace(".. compliance-obligations:start\n", ""), "utf-8"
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


CORRESPONDENCE_HEADER = (
    *("Apartado", "Procedencia", "Título", "Tratamiento", "Obligaciones"),
)


def correspondence(*cells: str) -> str:
    """Tabla de correspondencia de apartados, fuera de las marcas."""
    return "\n" + table(CORRESPONDENCE_HEADER, row(*cells))


def test_a_section_in_the_correspondence_table_is_not_missing(
    repository: Repository,
) -> None:
    add_row(
        repository,
        obligation(
            "I100-05", "1.0.0, §5", "Obligación", "Otra", "Identidad", "``SATISFIED``"
        ),
    )
    append(
        repository,
        correspondence(
            *("I100-04", "1.0.0, §4", "Contexto"),
            *("Sin obligación propia: contexto", "I100-03"),
        ),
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


CHANGE_HEADER = (
    *("Id", "Tipo", "Afecta", "Procedencia", "Autoridad", "Alcance"),
    *("Desde", "Hasta", "Evidencia"),
)
CRITERION_HEADER = ("Criterio", "Condición", "Estado", "Evidencia", "Pendiente")


def changes(*rows: str) -> str:
    return "\n" + region("compliance-changes", table(CHANGE_HEADER, *rows))


def criteria(*rows: str) -> str:
    return "\n" + region("compliance-criteria", table(CRITERION_HEADER, *rows))


def add_change(repository: Repository, kind: str, since: str, until: str) -> None:
    append(
        repository,
        changes(
            row(
                *("AC-01", kind, "I100-03", "1.0.1, §6", "El Responsable"),
                *("Agentes", since, until, "Texto"),
            )
        ),
    )
    set_cell(repository, "I100-03", 6, "ADR; AC-01")


def add_criteria(repository: Repository, *rows: str) -> None:
    append(repository, criteria(*rows))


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
        obligation(
            "I110-01", "1.1.0, §1", "Obligación", "Otra", "Identidad", "``SATISFIED``"
        ),
    )

    assert "instruction 1.1.0 has no declared population" in problems(repository)


def test_a_declared_instruction_without_obligations_fails(
    repository: Repository,
) -> None:
    text = repository.matrix.read_text("utf-8")
    population = row("1.0.0", "3", "Prueba")
    repository.matrix.write_text(
        text.replace(population, population + row("1.2.1", "9", "X")), "utf-8"
    )

    assert "instruction 1.2.1 has no obligation" in problems(repository)


def test_missing_population_markers_fail(repository: Repository) -> None:
    text = repository.matrix.read_text("utf-8")
    repository.matrix.write_text(
        text.replace(".. compliance-population:start\n", ""), "utf-8"
    )

    assert "missing compliance-population markers" in problems(repository)


@pytest.mark.parametrize(
    ("state", "pending", "message"),
    [
        ("``NOT_VERIFIED``", "No comprobable", "without a §92 class"),
        ("``NOT_VERIFIED``", "Actividad no realizada: x", "without a §92 class"),
        ("``PARTIAL``", "Falta algo", "without a §95 class"),
        ("``PENDING``", "—", "without a §95 class"),
        ("``DEFERRED``", "Bloqueo real: x", "without «Diferida deliberadamente»"),
        ("``NONCOMPLIANT``", "Bloqueo real: x", "without «Acción correctiva:»"),
    ],
)
def test_an_unsatisfied_obligation_classifies_what_is_missing(
    repository: Repository, state: str, pending: str, message: str
) -> None:
    set_obligation_state(repository, "I100-03", state)
    if "NONCOMPLIANT" in state:
        append(repository, noncompliance(noncompliance_row()))
    set_cell(repository, "I100-03", 7, pending)

    assert f"I100-03 is {state.strip('`')} {message}" in problems(repository)


@pytest.mark.parametrize(
    ("state", "pending"),
    [
        ("``NOT_VERIFIED``", "Evidencia perdida: la respuesta no se versionó"),
        ("``PARTIAL``", "Decisión del Responsable: aprobar"),
        ("``DEFERRED``", "Diferida deliberadamente: campaña final"),
        ("``NONCOMPLIANT``", "Acción correctiva: ninguna posible"),
    ],
)
def test_a_classified_obligation_passes(
    repository: Repository, state: str, pending: str
) -> None:
    set_obligation_state(repository, "I100-03", state)
    if "NONCOMPLIANT" in state:
        append(repository, noncompliance(noncompliance_row()))
    set_cell(repository, "I100-03", 7, pending)

    assert run(repository, "--write").returncode == 0


def test_a_correspondence_to_a_missing_obligation_fails(
    repository: Repository,
) -> None:
    append(
        repository,
        correspondence("I100-04", "1.0.0, §4", "Otro", "Reiterada", "I100-09"),
    )
    set_population(repository, 4)

    assert "correspondence I100-04 refers to missing I100-09" in problems(repository)


def test_an_unknown_correspondence_treatment_fails(repository: Repository) -> None:
    append(
        repository,
        correspondence("I100-04", "1.0.0, §4", "Otro", "Repetida", "I100-03"),
    )
    set_population(repository, 4)

    assert "unknown treatment 'Repetida'" in problems(repository)


def test_an_exception_covering_the_execution_passes_and_is_reported(
    repository: Repository,
) -> None:
    add_change(repository, "Excepción", "1.0.0", "1.0.0")

    assert run(repository, "--write").returncode == 0
    structure = read_document(repository.matrix)
    rows = [cells[:3] for t in structure.tables for cells in t.cells()]
    assert ["Exceptuada en su ejecución", "1", "1"] in rows
    assert ["Vigente sin cambios", "2", "1"] in rows


@pytest.mark.parametrize(
    ("kind", "state"),
    [
        ("Sustitución", "``NONCOMPLIANT``"),
        ("Sustitución", "``PENDING``"),
        ("Excepción", "``NONCOMPLIANT``"),
        ("Modificación", "``NOT_APPLICABLE``"),
    ],
)
def test_a_verdict_that_contradicts_a_covering_change_fails(
    repository: Repository, kind: str, state: str
) -> None:
    add_change(repository, kind, "1.0.0", "—")
    set_obligation_state(repository, "I100-03", state)
    if "NONCOMPLIANT" in state:
        append(repository, noncompliance(noncompliance_row()))
    set_cell(repository, "I100-03", 7, "Bloqueo real: Acción correctiva: x")

    assert f"I100-03 is {state.strip('`')} but AC-01 ({kind}) covers" in problems(
        repository
    )


def test_a_later_substitution_keeps_the_historical_verdict(
    repository: Repository,
) -> None:
    add_change(repository, "Sustitución", "1.2.1", "—")
    set_obligation_state(repository, "I100-03", "``NONCOMPLIANT``")
    append(repository, noncompliance(noncompliance_row()))
    set_cell(repository, "I100-03", 7, "Acción correctiva: ninguna posible")

    assert run(repository, "--write").returncode == 0
    assert has_row(
        repository,
        *("Cambiada después de su ejecución", "1", "0", "0", "0", "0", "0", "1"),
    )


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
    ("cells", "message"),
    [
        (
            ("AC-02", "Excepción", "I100-09", "1.0.1", "R", "A", "1.0.0", "—", "T"),
            "AC-02 affects I100-09, which is not an obligation",
        ),
        (
            ("AC-02", "Derogación", "I100-02", "1.0.1", "R", "A", "1.0.0", "—", "T"),
            "AC-02 has unknown change type 'Derogación'",
        ),
        (
            ("AC-02", "Excepción", "I100-02", "1.0.1", "R", "A", "1.2.0", "1.1.0", "T"),
            "AC-02 ends before it starts",
        ),
        (
            ("AC-02", "Excepción", "I100-02", "1.0.1", "R", "A", "pronto", "—", "T"),
            "AC-02 has an invalid «Desde»",
        ),
        (
            ("AC-02", "Excepción", "I100-02", "—", "R", "A", "1.0.0", "—", "T"),
            "AC-02 has no provenance",
        ),
        (
            ("AC-02", "Excepción", "I100-02", "1.0.1", "R", "A", "1.0.0", "—", "—"),
            "AC-02 has no evidence",
        ),
        (
            ("AC-2", "Excepción", "I100-02", "1.0.1", "R", "A", "1.0.0", "—", "T"),
            "invalid change id",
        ),
    ],
)
def test_an_invalid_authorized_change_fails(
    repository: Repository, cells: tuple[str, ...], message: str
) -> None:
    append(repository, changes(row(*cells)))
    set_cell(repository, "I100-02", 6, "ADR; AC-02; AC-2")

    assert message in problems(repository)


def test_a_change_listed_twice_fails(repository: Repository) -> None:
    change = row("AC-01", "Excepción", "I100-03", "1.0.1", "R", "A", "1.0.0", "—", "T")
    append(repository, changes(change, change))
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


SATISFIED_CRITERION = row("I100-03.1", "Una parte", "``SATISFIED``", "ADR", "—")
PENDING_CRITERION = row(
    *("I100-03.2", "Otra parte", "``PENDING``", "—"),
    "Pendiente de instrucciones anteriores: falta",
)


def test_criteria_consistent_with_their_obligation_pass(
    repository: Repository,
) -> None:
    add_criteria(repository, SATISFIED_CRITERION, PENDING_CRITERION)
    set_obligation_state(repository, "I100-03", "``PARTIAL``")
    set_cell(repository, "I100-03", 7, "Pendiente de instrucciones anteriores: x")

    assert run(repository, "--write").returncode == 0
    assert has_row(repository, "Explícitos (1 obligaciones)", "2", "1", "0", "1")


def test_an_obligation_hiding_a_pending_criterion_fails(
    repository: Repository,
) -> None:
    add_criteria(repository, SATISFIED_CRITERION, PENDING_CRITERION)

    assert "I100-03 is SATISFIED but its criteria consolidate to PARTIAL" in problems(
        repository
    )


@pytest.mark.parametrize(
    ("cells", "message"),
    [
        (
            ("I100-09.1", "X", "``SATISFIED``", "ADR", "—"),
            "I100-09.1 belongs to no obligation",
        ),
        (("I100-03.2", "X", "``SATISFIED``", "ADR", "—"), "not numbered 1..n"),
        (
            ("I100-03.1", "X", "``SATISFIED``", "—", "—"),
            "I100-03.1 is SATISFIED without evidence",
        ),
        (
            ("I100-03.1", "X", "``PENDING``", "—", "Falta"),
            "I100-03.1 is PENDING without a §95",
        ),
        (("I100-03.1", "X", "``HECHO``", "ADR", "—"), "I100-03.1 has unknown state"),
        (("I100-03-1", "X", "``SATISFIED``", "ADR", "—"), "invalid criterion id"),
    ],
)
def test_an_inconsistent_criterion_fails(
    repository: Repository, cells: tuple[str, ...], message: str
) -> None:
    add_criteria(repository, row(*cells))

    assert message in problems(repository)


def test_a_criterion_listed_twice_fails(repository: Repository) -> None:
    add_criteria(repository, SATISFIED_CRITERION, SATISFIED_CRITERION)

    assert "I100-03 lists a criterion twice" in problems(repository)


def test_metrics_edited_by_hand_fail(repository: Repository) -> None:
    text = repository.matrix.read_text("utf-8")
    total = "   * - Total\n     - 3\n     - 2\n"
    assert total in text
    repository.matrix.write_text(
        text.replace(total, "   * - Total\n     - 3\n     - 3\n", 1), "utf-8"
    )

    assert "compliance-metrics is out of date" in problems(repository)


# Instrucción 1.3.0, §106: cada incumplimiento tiene un registro que separa la
# corrección, la acción preventiva, el estado de resolución y la aplicabilidad
# actual; «Resuelto» no cambia el veredicto. Anulación registrada en la matriz,
# §5.4 (R23 a R26).

NONCOMPLIANCE_HEADER = (
    *("Registro", "Causa", "Alcance", "Evidencia", "Consecuencia"),
    *("Acción correctiva", "Acción preventiva", "Dependencias", "Verificación"),
    *("Resolución", "Aplicabilidad actual", "Estado resultante"),
)


def noncompliance(*rows: str) -> str:
    return "\n" + region("compliance-noncompliance", table(NONCOMPLIANCE_HEADER, *rows))


def noncompliance_row(
    identifier: str = "I100-03",
    *,
    preventive: str = "Regla nueva",
    verification: str = "Comprobada",
    resolution: str = "Resuelto",
    applicability: str = "Rige",
    resulting: str = "``NONCOMPLIANT``: antecedente",
) -> str:
    return row(
        *(identifier, "Causa", "Alcance", "Evidencia", "Consecuencia", "Corregido"),
        *(preventive, "Ninguna", verification, resolution, applicability, resulting),
    )


def make_noncompliant(repository: Repository, *rows: str) -> None:
    set_obligation_state(repository, "I100-03", "``NONCOMPLIANT``")
    set_cell(repository, "I100-03", 7, "Acción correctiva: corregir")
    if rows:
        append(repository, noncompliance(*rows))


def test_a_resolved_noncompliance_keeps_its_verdict_and_passes(
    repository: Repository,
) -> None:
    make_noncompliant(repository, noncompliance_row())

    result = run(repository, "--write")

    assert result.returncode == 0, result.stdout
    assert has_row(
        repository, "Identidad", "2", "2", "1", "0", "1", "0", "NONCOMPLIANT"
    )


def test_a_noncompliance_without_its_record_fails(repository: Repository) -> None:
    make_noncompliant(
        repository,
        noncompliance_row("I100-02", resolution="Resuelto", resulting="``SATISFIED``"),
    )

    assert "I100-03 is NONCOMPLIANT without a noncompliance record" in problems(
        repository
    )


@pytest.mark.parametrize(
    ("record", "message"),
    [
        (noncompliance_row(resolution="Cerrado"), "unknown resolution 'Cerrado'"),
        (
            noncompliance_row(preventive="—"),
            "is Resuelto without a preventive action and its verification",
        ),
        (
            noncompliance_row(verification="Ninguna"),
            "is Resuelto without a preventive action and its verification",
        ),
        (noncompliance_row(applicability="—"), "does not state its current"),
        (
            noncompliance_row(resulting="``SATISFIED``: corregido"),
            "gives a resulting state that is not the obligation's (NONCOMPLIANT)",
        ),
        (noncompliance_row("I100-09"), "I100-09 refers to a missing obligation"),
    ],
)
def test_an_inconsistent_noncompliance_record_fails(
    repository: Repository, record: str, message: str
) -> None:
    make_noncompliant(repository, record)

    assert message in problems(repository)


def test_an_open_record_requires_a_noncompliant_obligation(
    repository: Repository,
) -> None:
    append(
        repository,
        noncompliance(
            noncompliance_row(resolution="Abierto", resulting="``SATISFIED``")
        ),
    )

    assert "I100-03 is Abierto but the obligation is SATISFIED" in problems(repository)


def test_a_noncompliance_record_listed_twice_fails(repository: Repository) -> None:
    make_noncompliant(repository, noncompliance_row(), noncompliance_row())

    assert "noncompliance I100-03 is listed 2 times" in problems(repository)


@pytest.mark.parametrize(
    ("cell", "expected"),
    [
        ("``NONCOMPLIANT``: sin corrección", "NONCOMPLIANT"),
        ("``SATISFIED``, con vigencia", "SATISFIED"),
        ("`NONCOMPLIANT`", "NONCOMPLIANT"),
        ("", ""),
    ],
)
def test_the_resulting_state_is_the_first_word(cell: str, expected: str) -> None:
    assert compliance_noncompliance.resulting_state(cell) == expected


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


# Instrucción 1.2.1, §62 a §76: la matriz se lee en reStructuredText con los
# lectores comunes; las vistas se escriben como list-table.

RST_ROWS = (
    ("I100-01", "1.0.0, §1", "Apartado", "Objetivo", "Propósito", "NOT_APPLICABLE"),
    ("I100-02", "1.0.0, §2", "Obligación", "Identidad", "Identidad", "SATISFIED"),
    ("I100-03", "1.0.0, §3", "Obligación", "Nombre", "Identidad", "SATISFIED"),
)


def rst_matrix(rows: tuple[tuple[str, ...], ...] = RST_ROWS) -> str:
    """Matriz con las filas dadas en la tabla de obligaciones."""
    text = MATRIX
    start, end = obligations_region(text)
    lines = [
        obligation(
            *(identifier, provenance, kind, title, scope, f"``{state}``"),
            "—" if state == "NOT_APPLICABLE" else "ADR",
        )
        for identifier, provenance, kind, title, scope, state in rows
    ]
    content = table(OBLIGATION_HEADER, *lines)
    return text[:start] + f".. compliance-obligations:start\n\n{content}\n" + text[end:]


@pytest.fixture
def rst_repository(tmp_path: Path) -> Repository:
    repository = Repository(tmp_path / "rst", "doc")
    repository.matrix.parent.mkdir(parents=True)
    repository.matrix.write_text(rst_matrix(), "utf-8")
    written = run(repository, "--write")
    assert written.returncode == 0, written.stdout
    return repository


def test_an_rst_matrix_passes_with_views_written_as_list_tables(
    rst_repository: Repository,
) -> None:
    result = run(rst_repository)

    assert result.returncode == 0, result.stdout
    assert "obligations: 3; applicable: 2" in result.stdout
    text = rst_repository.matrix.read_text("utf-8")
    scopes = text.split(".. compliance-scopes:start")[1].split(".. compliance-")[0]
    assert ".. list-table::" in scopes
    assert "     - ``SATISFIED``" in scopes
    assert "<!--" not in text


def test_the_obligation_and_population_rows_are_read_as_written(
    rst_repository: Repository,
) -> None:
    structure = read_document(rst_repository.matrix)

    obligations = check_compliance.region(structure, "compliance-obligations")
    population = check_compliance.region(structure, "compliance-population")
    assert obligations is not None
    assert [cells[:6] for cells in obligations] == [list(r) for r in RST_ROWS]
    assert population == [["1.0.0", "3", "Prueba"]]


def test_an_rst_matrix_detects_the_same_defects(tmp_path: Path) -> None:
    defective = (
        ("I100-02", "1.0.0, §2", "Obligación", "Identidad", "Identidad", "DONE"),
        ("I100-02", "1.0.0, §2", "Obligación", "Otra", "Identidad", "SATISFIED"),
        ("I100-04", "1.0.0, §4", "Obligación", "Nombre", "Identidad", "SATISFIED"),
    )
    repository = Repository(tmp_path, "doc")
    repository.matrix.parent.mkdir(parents=True)
    repository.matrix.write_text(rst_matrix(defective), "utf-8")

    result = run(repository)

    assert result.returncode == 1
    for message in (
        "I100-02 has unknown state",
        "I100-02 is listed 2 times",
        "I100-01 is missing",
        "covers 4 sections, 3 declared",
    ):
        assert message in result.stdout


def test_a_matrix_in_markdown_is_refused(tmp_path: Path) -> None:
    repository = Repository(tmp_path, "doc")
    repository.matrix.parent.mkdir(parents=True)
    repository.matrix.with_suffix(".md").write_text("# Cumplimiento\n", "utf-8")

    result = run(repository)

    assert result.returncode == 2
    assert "unrecognized format (compliance-matrix.md)" in result.stdout


def test_a_matrix_in_an_unrecognized_format_is_refused(tmp_path: Path) -> None:
    repository = Repository(tmp_path, "doc")
    repository.matrix.parent.mkdir(parents=True)
    repository.matrix.with_suffix(".txt").write_text(MATRIX, "utf-8")

    result = run(repository)

    assert result.returncode == 2
    assert "unrecognized format" in result.stdout


def test_a_non_uniform_obligation_table_is_refused(
    rst_repository: Repository,
) -> None:
    path = rst_repository.matrix
    text = path.read_text("utf-8")
    path.write_text(text.replace("     - Nombre\n", "", 1), "utf-8")

    result = run(rst_repository)

    assert result.returncode == 2
    assert "REFUSED" in result.stdout


def test_an_unreadable_rst_matrix_is_refused(rst_repository: Repository) -> None:
    path = rst_repository.matrix
    path.write_text(path.read_text("utf-8") + "\n.. unknown-directive::\n", "utf-8")

    result = run(rst_repository)

    assert result.returncode == 2
    assert "REFUSED" in result.stdout


def test_removing_the_whole_noncompliance_table_fails(repository: Repository) -> None:
    make_noncompliant(repository)

    assert "I100-03 is NONCOMPLIANT without a noncompliance record" in problems(
        repository
    )
