"""Clasificación de las pruebas en poblaciones independientes (1.2.0, §51)."""

import json
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

from tests.populations import UNCLASSIFIED, from_terminal_stats, population_of

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize(
    ("path", "population", "area"),
    [
        ("tests/jobs/test_job.py", "product", "jobs"),
        ("tests/workers/test_process_worker_pool.py", "product", "workers"),
        (
            "tests/dependency_rules/test_import_contracts.py",
            "verifiers",
            "dependency_rules",
        ),
        ("tests/tools/requirements/test_x.py", "verifiers", "tools/requirements"),
        ("tests/tools/verification/test_x.py", "verifiers", "tools/verification"),
        ("tests/tools/governance/test_x.py", "governance", "tools/governance"),
        ("tests/tools/repository/test_x.py", "governance", "tools/repository"),
        ("tests/tools/documentation/test_x.py", "documentation", "tools/documentation"),
        ("tests/documentation/test_x.py", "documentation", "documentation"),
        ("tests/tools/research/test_x.py", "tools", "tools/research"),
        ("tests/scripts/test_acquire_ffmpeg.py", "tools", "scripts"),
        ("tests/test_real_environment_guard.py", "test-infrastructure", "tests"),
        ("tests/somewhere_new/test_x.py", UNCLASSIFIED, "somewhere_new"),
        ("tests/tools/unknown/test_x.py", UNCLASSIFIED, "tools"),
    ],
)
def test_the_population_follows_the_directory_of_the_test_file(
    path: str, population: str, area: str
) -> None:
    assert population_of(path) == (population, area)


def test_every_test_file_has_exactly_one_known_population() -> None:
    files = sorted(
        path.relative_to(ROOT).as_posix()
        for path in (ROOT / "tests").rglob("test_*.py")
    )

    unclassified = [path for path in files if population_of(path)[0] == UNCLASSIFIED]

    assert files
    assert unclassified == []


def report(nodeid: str) -> SimpleNamespace:
    return SimpleNamespace(nodeid=nodeid)


def test_a_test_with_several_reports_counts_once_with_its_worst_outcome() -> None:
    passed_then_error = "tests/jobs/test_job.py::test_a"
    stats = {
        "passed": [report(passed_then_error), report("tests/jobs/test_job.py::test_b")],
        "error": [report(passed_then_error)],
        "skipped": [report("tests/tools/repository/test_x.py::test_c")],
    }

    summary = from_terminal_stats(stats)

    product = summary["populations"]["product"]
    assert (product["passed"], product["error"], product["total"]) == (1, 1, 2)
    assert summary["populations"]["governance"]["skipped"] == 1
    assert summary["totals"]["total"] == 3


def test_a_run_reports_each_population_and_the_deselected_conditions(
    tmp_path: Path,
) -> None:
    output = tmp_path / "populations.json"
    files = [
        "tests/tools/repository/test_check_commit_message.py",
        "tests/jobs/test_media_key.py",
        "tests/command_line/test_youtube_challenge_solving.py",
    ]

    result = subprocess.run(
        [
            *(sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"),
            *files,
            *("--population-summary", str(output)),
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
        timeout=300,
    )

    assert result.returncode == 0, result.stdout
    assert "test populations" in result.stdout
    summary = json.loads(output.read_text("utf-8"))
    assert summary["markexpr"] == "not windows and not network"
    assert summary["populations"]["governance"]["passed"] == 6
    assert summary["populations"]["product"]["passed"] == 4
    assert summary["populations"]["product"]["deselected"] == 1
    assert summary["deselected_by_condition"]["network"] == {"product": 1}
    assert summary["totals"]["total"] == 11
