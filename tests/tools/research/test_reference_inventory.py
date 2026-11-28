import csv
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).parents[3]
MODULE = "tools.research.reference_inventory"
HEADER = ["path", "area", "category", "depth", "state", "applicability", "relation"]


@pytest.fixture
def reference(tmp_path: Path) -> tuple[Path, str]:
    repository = tmp_path / "reference"
    for name in ("source/area/a.rst", "source/area/b.rst", "source/other/c.rst"):
        (repository / name).parent.mkdir(parents=True, exist_ok=True)
        (repository / name).write_text("x\n", "utf-8")
    environment = ["-c", "user.name=t", "-c", "user.email=t@example.com"]
    subprocess.run(["git", "init", "-q", str(repository)], check=True)
    subprocess.run(["git", "-C", str(repository), "add", "."], check=True)
    subprocess.run(
        ["git", "-C", str(repository), *environment, "commit", "-q", "-m", "x"],
        check=True,
    )
    commit = subprocess.run(
        ["git", "-C", str(repository), "rev-parse", "HEAD"],
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()
    return repository, commit


def write_data(path: Path, rows: list[tuple[str, str]]) -> Path:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(HEADER)
        for name, state in rows:
            writer.writerow([name, "area", "c", "d", state, "—", "—"])
    return path


def run(
    repository: Path, commit: str, data: Path, output: Path | None = None
) -> subprocess.CompletedProcess[str]:
    command = [
        sys.executable,
        "-m",
        MODULE,
        "--repository",
        str(repository),
        "--commit",
        commit,
        "--scope",
        "area",
        "--data",
        str(data),
    ]
    if output:
        command += ["--output", str(output)]
    return subprocess.run(
        command, capture_output=True, text=True, check=False, timeout=60, cwd=ROOT
    )


def test_a_complete_inventory_passes_and_is_rendered(
    reference: tuple[Path, str], tmp_path: Path
) -> None:
    repository, commit = reference
    data = write_data(
        tmp_path / "d.csv", [("area/a.rst", "EXAMINED"), ("area/b.rst", "EXCLUDED")]
    )
    output = tmp_path / "out.md"

    result = run(repository, commit, data, output)

    assert result.returncode == 0, result.stdout
    text = output.read_text("utf-8")
    assert "| `area/a.rst` |" in text
    assert "| **Total** | **2** |" in text


def test_the_table_is_written_between_the_document_markers(
    reference: tuple[Path, str], tmp_path: Path
) -> None:
    repository, commit = reference
    data = write_data(
        tmp_path / "d.csv", [("area/a.rst", "EXAMINED"), ("area/b.rst", "EXCLUDED")]
    )
    output = tmp_path / "doc.md"
    output.write_text(
        "# Doc\n\n<!-- reference-inventory:start -->\nold\n"
        "<!-- reference-inventory:end -->\n\nTail\n",
        "utf-8",
    )

    assert run(repository, commit, data, output).returncode == 0

    text = output.read_text("utf-8")
    assert text.startswith("# Doc") and text.endswith("Tail\n")
    assert "old" not in text and "| `area/b.rst` |" in text


def test_a_missing_element_fails(reference: tuple[Path, str], tmp_path: Path) -> None:
    repository, commit = reference
    data = write_data(tmp_path / "d.csv", [("area/a.rst", "EXAMINED")])

    result = run(repository, commit, data)

    assert result.returncode == 1
    assert "missing row: area/b.rst" in result.stdout


def test_an_element_not_in_the_reference_and_an_unknown_state_fail(
    reference: tuple[Path, str], tmp_path: Path
) -> None:
    repository, commit = reference
    data = write_data(
        tmp_path / "d.csv",
        [
            ("area/a.rst", "READ"),
            ("area/b.rst", "EXAMINED"),
            ("area/z.rst", "EXAMINED"),
        ],
    )

    result = run(repository, commit, data)

    assert result.returncode == 1
    assert "not in the reference: area/z.rst" in result.stdout
    assert "unknown state 'READ': area/a.rst" in result.stdout


def test_an_unreadable_reference_is_refused(tmp_path: Path) -> None:
    data = write_data(tmp_path / "d.csv", [("area/a.rst", "EXAMINED")])

    result = run(tmp_path / "absent", "deadbeef", data)

    assert result.returncode == 2
    assert "REFUSED" in result.stdout


def test_an_empty_population_is_refused(
    reference: tuple[Path, str], tmp_path: Path
) -> None:
    repository, commit = reference
    data = write_data(tmp_path / "d.csv", [])

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            MODULE,
            "--repository",
            str(repository),
            "--commit",
            commit,
            "--scope",
            "missing-area",
            "--data",
            str(data),
        ],
        capture_output=True,
        text=True,
        check=False,
        timeout=60,
        cwd=ROOT,
    )

    assert result.returncode == 2
    assert "empty population" in result.stdout


def test_the_table_is_written_in_rst_between_the_comment_markers(
    reference: tuple[Path, str], tmp_path: Path
) -> None:
    repository, commit = reference
    data = write_data(
        tmp_path / "d.csv", [("area/a.rst", "EXAMINED"), ("area/b.rst", "EXCLUDED")]
    )
    output = tmp_path / "doc.rst"
    output.write_text(
        "===\nDoc\n===\n\n.. reference-inventory:start\n\nold\n\n"
        ".. reference-inventory:end\n\nTail\n",
        "utf-8",
    )

    assert run(repository, commit, data, output).returncode == 0
    first = output.read_text("utf-8")
    assert run(repository, commit, data, output).returncode == 0

    assert output.read_text("utf-8") == first
    assert first.startswith("===\nDoc") and first.endswith("Tail\n")
    assert "old" not in first and "<!--" not in first
    assert ".. reference-inventory:start\n\nCommit ``" in first
    assert "   * - ``area/b.rst``\n     - area\n" in first
    assert ".. list-table::\n   :header-rows: 1" in first
