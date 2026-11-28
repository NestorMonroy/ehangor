"""El control de informes por versión (instrucción ehangor 1.2.1, §34 y §41).

Cada prueba crea una raíz documental en una carpeta temporal y ejecuta el
control como lo ejecutaría una persona, con su código de salida. Las pruebas
directas de `classify` fijan qué nombres son informes por versión y cuáles son
evidencia o identificadores legítimos.
"""

import subprocess
import sys
from pathlib import Path

import pytest

from tools.documentation.check_report_identity import classify

ROOT = Path(__file__).resolve().parents[3]


def write(root: Path, names: list[str]) -> Path:
    for name in names:
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text("# Documento\n", "utf-8")
    return root


def run(root: Path, *options: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [
            sys.executable,
            "-m",
            "tools.documentation.check_report_identity",
            "--root",
            str(root),
            *options,
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )


@pytest.mark.parametrize(
    "name",
    [
        "report-1-2-1.md",
        "report-1-3-0.rst",
        "compliance-1-2-1.md",
        "instruction-1.2.1-summary.md",
        "closure_report_1_2_1.txt",
        "execution-status-2026-11-28.md",
        "informe-v3.md",
    ],
)
def test_a_report_named_by_a_version_or_a_date_is_detected(name: str) -> None:
    assert classify(name) is not None


@pytest.mark.parametrize(
    "name",
    [
        "adr-0038-ffmpeg-dated-release.md",
        "uc-03-enqueue-playlist.md",
        "t42-results.md",
        "t33-process-tree-termination.md",
        "execution-register.md",
        "final-report.md",
        "iteration-plan-e3.md",
        "00-vocabulary.md",
        "release-1-2-0-notes.md",
    ],
)
def test_numbers_identifiers_and_reports_without_version_are_not_reports(
    name: str,
) -> None:
    assert classify(name) is None


def test_a_documentation_root_without_versioned_reports_passes(tmp_path: Path) -> None:
    root = write(
        tmp_path / "docs" / "source",
        [
            "index.md",
            "project-management/execution-register.md",
            "project-management/succession/final-report.md",
            "quality/experiments/t42-results.md",
        ],
    )
    (root / "quality/experiments/closure-1-2-0-checks.json").write_text("{}", "utf-8")

    result = run(root)

    assert result.returncode == 0, result.stdout
    assert "4 narrative documents; 0 per-version reports" in result.stdout


def test_a_new_per_version_report_fails_and_is_named(tmp_path: Path) -> None:
    root = write(
        tmp_path / "docs" / "source",
        ["index.md", "project-management/succession/report-1-2-1.md"],
    )

    result = run(root)

    assert result.returncode == 1
    assert "project-management/succession/report-1-2-1.md" in result.stdout
    assert "1 per-version reports" in result.stdout


def test_structured_evidence_with_the_execution_in_its_name_passes(
    tmp_path: Path,
) -> None:
    root = write(tmp_path / "docs" / "source", ["index.md"])
    for name in ("closure-1-2-1-checks.json", "report-1-2-1.csv"):
        (root / "quality" / "experiments").mkdir(parents=True, exist_ok=True)
        (root / "quality" / "experiments" / name).write_text("{}", "utf-8")

    result = run(root)

    assert result.returncode == 0, result.stdout


def test_the_former_third_party_folder_is_not_excluded(tmp_path: Path) -> None:
    root = write(
        tmp_path / "docs" / "source",
        ["index.rst", "knowledge-base/references/vendor-report-1-0-0.rst"],
    )

    result = run(root)

    assert result.returncode == 1
    assert "vendor-report-1-0-0.rst" in result.stdout


def test_an_allowed_path_is_reported_apart_and_passes(tmp_path: Path) -> None:
    root = write(tmp_path / "docs" / "source", ["index.md", "legacy/report-1-0-0.md"])

    result = run(root, "--allow", "legacy/report-1-0-0.md")

    assert result.returncode == 0, result.stdout
    assert "legacy/report-1-0-0.md: admitted by --allow" in result.stdout


def test_a_missing_root_is_refused_not_passed(tmp_path: Path) -> None:
    result = run(tmp_path / "missing")

    assert result.returncode == 2
    assert "REFUSED" in result.stdout


def test_a_root_without_narrative_documents_is_refused_not_passed(
    tmp_path: Path,
) -> None:
    root = tmp_path / "docs" / "source"
    root.mkdir(parents=True)
    (root / "data.json").write_text("{}", "utf-8")

    result = run(root)

    assert result.returncode == 2
    assert "REFUSED" in result.stdout


def test_the_build_output_inside_the_root_is_excluded_by_default(
    tmp_path: Path,
) -> None:
    root = write(
        tmp_path / "doc",
        ["index.rst", "_build/html/_sources/report-1-2-1.rst.txt", "_build/x.md"],
    )

    result = run(root)

    assert result.returncode == 0, result.stdout
    assert "1 narrative documents" in result.stdout
