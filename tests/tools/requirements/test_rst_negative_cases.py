"""Casos negativos de la lectura en los dos formatos (instrucción 1.2.1, §70 y §71).

Cada caso parte de una copia del fixture Markdown o RST equivalente
(`fixtures/`), introduce un defecto y comprueba el veredicto del verificador:
`FAIL` (1) cuando el defecto está demostrado en el modelo, `REFUSED` (2)
cuando el lector no puede interpretar lo que se le pide o la población
esperada no existe. Nunca 0: un documento que no se entendió no se da por
leído.
"""

import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
FIXTURES = Path(__file__).resolve().parent / "fixtures"
FORMATS = {
    "markdown": (FIXTURES / "markdown", "docs/source", ".md"),
    "rst": (FIXTURES / "rst", "doc", ".rst"),
}
UC_01 = "requirements/use-cases/uc-01-enqueue"


def prepare(tmp_path: Path, format: str) -> tuple[Path, str, str]:
    source, documentation, suffix = FORMATS[format]
    root = tmp_path / format
    shutil.copytree(source, root)
    return root, documentation, suffix


def edit(
    root: Path, documentation: str, stem: str, suffix: str, old: str, new: str
) -> None:
    path = root / documentation / f"{stem}{suffix}"
    text = path.read_text("utf-8")
    assert old in text, (path, old)
    path.write_text(text.replace(old, new, 1), "utf-8")


def verify(root: Path, documentation: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [
            *(sys.executable, "-m", "tools.requirements.check_requirements_model"),
            *("--root", str(root), "--documentation-root", documentation),
        ],
        capture_output=True,
        text=True,
        check=False,
        timeout=120,
        cwd=ROOT,
    )


# (identificador, documento, {formato: (texto, sustituto)}, código, mensaje)
EDITS = [
    (
        "duplicate-identifier",
        "requirements/business-rules",
        {
            "markdown": (
                "| BR-02 | Cola | Un job encolado conserva su prioridad |",
                "| BR-02 | Cola | Un job encolado conserva su prioridad |\n"
                "| BR-02 | Cola | Repetida |",
            ),
            "rst": (
                "     - Un job encolado conserva su prioridad",
                "     - Un job encolado conserva su prioridad\n"
                "   * - BR-02\n     - Cola\n     - Repetida",
            ),
        },
        1,
        "BR-02 defined 2 times",
    ),
    (
        "modified-identifier",
        UC_01,
        {
            "markdown": ("# UC-01: Encolar", "# UC-07: Encolar"),
            "rst": ("UC-01: Encolar\n", "UC-07: Encolar\n"),
        },
        1,
        "title UC-07 does not match the file name",
    ),
    (
        "unknown-flow-state",
        UC_01,
        {
            "markdown": ("`[estado: defecto]`", "`[estado: quizá]`"),
            "rst": ("``[estado: defecto]``", "``[estado: quizá]``"),
        },
        1,
        "E1 has no valid [estado: ...] mark",
    ),
    (
        "unknown-decision-state",
        "project-management/governance",
        {
            "markdown": ("| Requisitos | Pendiente |", "| Requisitos | Dudosa |"),
            "rst": ("     - Pendiente", "     - Dudosa"),
        },
        1,
        "D-2 has unknown state 'Dudosa'",
    ),
    (
        "broken-reference",
        "requirements/traceability",
        {
            "markdown": ("# Trazabilidad\n", "# Trazabilidad\n\nVer UC-99.\n"),
            "rst": ("============\n\n", "============\n\nVer UC-99.\n\n"),
        },
        1,
        "undefined UC-99",
    ),
    (
        "missing-required-field",
        UC_01,
        {
            "markdown": (
                "- **Estado:** aceptado (Responsable). Implementación: parcial.\n",
                "",
            ),
            "rst": (":Estado: aceptado (Responsable). Implementación: parcial.\n", ""),
        },
        1,
        "missing title or Estado field",
    ),
    (
        "incomplete-flow",
        "requirements/use-cases/uc-02-candidate",
        {
            "markdown": (
                "1. El User elige compartir la cola.\n"
                "2. El sistema publica la cola en la carpeta indicada.\n",
                "Pendiente.\n",
            ),
            "rst": (
                "1. El User elige compartir la cola.\n"
                "2. El sistema publica la cola en la carpeta indicada.\n",
                "Pendiente.\n",
            ),
        },
        1,
        "UC-02 basic flow has no steps",
    ),
    (
        "incorrect-relation",
        "analysis/capabilities",
        {
            "markdown": (
                "| C2 | Cola compartida | UC-02 |",
                "| C2 | Cola compartida | UC-01 |",
            ),
            "rst": (
                "     - Cola compartida\n     - UC-02",
                "     - Cola compartida\n     - UC-01",
            ),
        },
        1,
        "UC-02 has no capability",
    ),
    (
        "flow-planned-that-does-not-exist",
        "project-management/iteration-plan-e3",
        {
            "markdown": ("| UC-01 | E1 | U2 |", "| UC-01 | E1, A9 | U2 |"),
            "rst": ("     - E1\n     - U2", "     - E1, A9\n     - U2"),
        },
        1,
        "UC-01 A9 is implemented or does not exist",
    ),
    (
        "invalid-table",
        "requirements/business-rules",
        {
            "markdown": (
                "| BR | Categoría | Regla |\n|---|---|---|",
                "| BR | Categoría | Regla |\n|---|---|",
            ),
            "rst": ("   * - BR-04\n     - Cola\n", "   * - BR-04\n"),
        },
        2,
        "same number of",
    ),
    (
        "interpretation-error",
        "requirements/business-rules",
        {
            "markdown": (
                "# Reglas de negocio\n",
                "# Reglas de negocio\n\n<!-- rules:start -->\n<!-- rules:start -->\n",
            ),
            "rst": (
                "=================\n\n",
                "=================\n\n.. unknown-directive:: x\n\n",
            ),
        },
        2,
        "",
    ),
]


@pytest.mark.parametrize("format", FORMATS)
@pytest.mark.parametrize(
    ("stem", "changes", "code", "message"),
    [case[1:] for case in EDITS],
    ids=[case[0] for case in EDITS],
)
def test_a_defect_gives_its_verdict_in_each_format(
    tmp_path: Path,
    format: str,
    stem: str,
    changes: dict[str, tuple[str, str]],
    code: int,
    message: str | dict[str, str],
) -> None:
    root, documentation, suffix = prepare(tmp_path, format)
    edit(root, documentation, stem, suffix, *changes[format])

    result = verify(root, documentation)

    assert result.returncode == code, result.stdout
    expected = message[format] if isinstance(message, dict) else message
    assert expected in result.stdout
    if code == 2:
        assert "REFUSED (no verdict emitted)" in result.stdout


@pytest.mark.parametrize("format", FORMATS)
def test_a_missing_document_is_refused(tmp_path: Path, format: str) -> None:
    root, documentation, suffix = prepare(tmp_path, format)
    (root / documentation / f"requirements/business-rules{suffix}").unlink()

    result = verify(root, documentation)

    assert result.returncode == 2
    assert "business-rules.md: canonical input missing" in result.stdout


@pytest.mark.parametrize("format", FORMATS)
def test_an_empty_use_case_population_is_refused(tmp_path: Path, format: str) -> None:
    root, documentation, _ = prepare(tmp_path, format)
    for path in (root / documentation / "requirements/use-cases").glob("uc-*"):
        path.unlink()

    result = verify(root, documentation)

    assert result.returncode == 2
    assert "no use case specification (empty population)" in result.stdout


@pytest.mark.parametrize("format", FORMATS)
def test_an_empty_catalog_population_is_refused(tmp_path: Path, format: str) -> None:
    root, documentation, suffix = prepare(tmp_path, format)
    path = root / documentation / f"project-management/risk-list{suffix}"
    path.write_text("Lista de riesgos vacía.\n", "utf-8")

    result = verify(root, documentation)

    assert result.returncode == 2
    assert "R: none found (empty population)" in result.stdout


@pytest.mark.parametrize("format", FORMATS)
def test_an_unrecognized_format_is_refused(tmp_path: Path, format: str) -> None:
    root, documentation, suffix = prepare(tmp_path, format)
    path = root / documentation / f"requirements/business-rules{suffix}"
    path.rename(path.with_suffix(".txt"))

    result = verify(root, documentation)

    assert result.returncode == 2
    assert "requirements/business-rules: unrecognized format" in result.stdout


def test_an_artifact_in_both_formats_is_refused(tmp_path: Path) -> None:
    root, documentation, _ = prepare(tmp_path, "markdown")
    shutil.copy(
        FIXTURES / "rst/doc/requirements/business-rules.rst",
        root / documentation / "requirements/business-rules.rst",
    )

    result = verify(root, documentation)

    assert result.returncode == 2
    assert "in more than one format (business-rules.md, business-rules.rst)" in (
        result.stdout
    )


def test_a_use_case_in_both_formats_is_defined_twice(tmp_path: Path) -> None:
    root, documentation, _ = prepare(tmp_path, "markdown")
    shutil.copy(
        FIXTURES / "rst/doc/requirements/use-cases/uc-02-candidate.rst",
        root / documentation / "requirements/use-cases/uc-02-candidate.rst",
    )

    result = verify(root, documentation)

    assert result.returncode == 1
    assert "UC-02 defined 2 times" in result.stdout


def test_a_label_repeated_in_one_rst_document_is_refused(tmp_path: Path) -> None:
    root, documentation, suffix = prepare(tmp_path, "rst")
    edit(root, documentation, UC_01, suffix, ".. _uc-01:\n", ".. _uc-01:\n.. _uc-01:\n")

    result = verify(root, documentation)

    assert result.returncode == 2
    assert "Duplicate explicit target name" in result.stdout


def test_an_rst_mark_in_title_reference_form_is_not_a_state(tmp_path: Path) -> None:
    root, documentation, suffix = prepare(tmp_path, "rst")
    edit(
        root,
        documentation,
        UC_01,
        suffix,
        "``[estado: implementado]``",
        "`[estado: implementado]`",
    )

    result = verify(root, documentation)

    assert result.returncode == 1
    assert "A1 has no valid [estado: ...] mark" in result.stdout


def test_an_rst_basic_flow_written_as_bullets_has_no_steps(tmp_path: Path) -> None:
    root, documentation, suffix = prepare(tmp_path, "rst")
    edit(
        root,
        documentation,
        "requirements/use-cases/uc-02-candidate",
        suffix,
        "1. El User elige compartir la cola.\n2. El sistema",
        "- El User elige compartir la cola.\n- El sistema",
    )

    result = verify(root, documentation)

    assert result.returncode == 1
    assert "UC-02 basic flow has no steps" in result.stdout


def test_an_rst_include_that_does_not_exist_is_refused(tmp_path: Path) -> None:
    root, documentation, _ = prepare(tmp_path, "rst")
    (root / documentation / "requirements/use-cases/uc-01-scenarios.inc").unlink()

    result = verify(root, documentation)

    assert result.returncode == 2
    assert "uc-01-scenarios.inc" in result.stdout
