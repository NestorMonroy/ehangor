"""run_checks.py: stop-on-error y registro de la ejecución (1.1.1, §76)."""

import json
import subprocess
import sys
from pathlib import Path
from typing import Any

from tools.verification import run_checks

ROOT = Path(__file__).resolve().parents[3]


def run_driver(
    tmp_path: Path, checks: list[tuple[str, str]]
) -> tuple[int, dict[str, Any]]:
    driver = tmp_path / "driver.py"
    record = tmp_path / "record.json"
    lines = [
        "import sys",
        f"sys.path.insert(0, {str(ROOT)!r})",
        "from tools.verification import run_checks",
        "run_checks.CHECKS = (",
        *(
            f"    ({name!r}, ([sys.executable, '-c', {code!r}],)),"
            for name, code in checks
        ),
        ")",
        "sys.exit(run_checks.main())",
    ]
    driver.write_text("\n".join(lines) + "\n", encoding="utf-8")
    result = subprocess.run(
        [sys.executable, str(driver), "--record", str(record)],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=False,
    )
    return result.returncode, json.loads(record.read_text("utf-8"))


def test_the_record_keeps_each_exit_code_and_what_did_not_run(tmp_path: Path) -> None:
    checks = [("first", "pass"), ("second", "import sys; sys.exit(3)"), ("third", "")]

    code, record = run_driver(tmp_path, checks)

    assert code == 3
    assert record["exit_code"] == 3
    assert [(c["name"], c["exit_code"]) for c in record["checks"]] == [
        ("first", 0),
        ("second", 3),
    ]
    assert record["not_run"] == ["third"]
    assert record["checks"][1]["commands"][0]["command"][-1] == (
        "import sys; sys.exit(3)"
    )


def test_the_record_names_its_environment_and_tools(tmp_path: Path) -> None:
    code, record = run_driver(tmp_path, [("only", "pass")])

    assert code == 0
    assert record["exit_code"] == 0
    assert record["python"] == ".".join(map(str, sys.version_info[:3]))
    assert set(record["tools"]) >= {"ruff", "mypy", "sphinx", "pytest"}
    assert record["date_utc"].endswith("+00:00")
    assert record["commit"] is None
    assert record["uv_lock_sha256"] is None


def test_run_checks_stops_at_the_first_failure_with_its_code(tmp_path: Path) -> None:
    driver = tmp_path / "driver.py"
    marker = tmp_path / "second_ran"
    failing = "import sys; print('x' * 100000); sys.exit(4)"
    second = f"open({str(marker)!r}, 'w')"
    driver.write_text(
        "import sys\n"
        f"sys.path.insert(0, {str(ROOT)!r})\n"
        "from tools.verification import run_checks\n"
        "run_checks.CHECKS = (\n"
        f"    ('first', ([sys.executable, '-c', {failing!r}],)),\n"
        f"    ('second', ([sys.executable, '-c', {second!r}],)),\n"
        ")\n"
        "sys.exit(run_checks.main())\n",
        encoding="utf-8",
    )

    result = subprocess.run(
        [sys.executable, str(driver)], capture_output=True, text=True, check=False
    )

    assert result.returncode == 4
    assert "not run (stop-on-error): second" in result.stdout
    assert not marker.exists()


def test_a_gate_stops_at_its_first_failing_verifier(tmp_path: Path) -> None:
    driver = tmp_path / "driver.py"
    record = tmp_path / "record.json"
    marker = tmp_path / "second_verifier_ran"
    second = f"open({str(marker)!r}, 'w')"
    driver.write_text(
        "import sys\n"
        f"sys.path.insert(0, {str(ROOT)!r})\n"
        "from tools.verification import run_checks\n"
        "run_checks.CHECKS = (\n"
        "    ('gate', (\n"
        "        [sys.executable, '-c', 'import sys; sys.exit(1)'],\n"
        f"        [sys.executable, '-c', {second!r}],\n"
        "    )),\n"
        "    ('next', ([sys.executable, '-c', 'pass'],)),\n"
        ")\n"
        "sys.exit(run_checks.main())\n",
        encoding="utf-8",
    )

    result = subprocess.run(
        [sys.executable, str(driver), "--record", str(record)],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 1
    assert not marker.exists()
    gates = json.loads(record.read_text("utf-8"))
    assert [len(gate["commands"]) for gate in gates["checks"]] == [1]
    assert gates["not_run"] == ["next"]


def test_the_requirements_gate_runs_requirements_compliance_and_workspace() -> None:
    gates = dict(run_checks.CHECKS)

    assert len(run_checks.CHECKS) == 7
    assert [command[-1] for command in gates["requirements"]] == [
        "tools.requirements.check_requirements_model",
        "tools.governance.check_compliance",
        "--git",
    ]
    assert gates["requirements"][2] == run_checks.WORKSPACE_COMMAND
    names = [command[-1] for commands in gates.values() for command in commands]
    assert names.count("tools.governance.check_compliance") == 1


def test_the_docs_gate_checks_links_disposition_and_reports_before_building() -> None:
    gates = dict(run_checks.CHECKS)

    assert gates["docs"] == (
        run_checks.LINKS_COMMAND,
        run_checks.DISPOSITION_COMMAND,
        run_checks.REPORT_IDENTITY_COMMAND,
        run_checks.DIAGRAMS_COMMAND,
        run_checks.DOCS_COMMAND,
    )
    modules = [c[2] for commands in gates.values() for c in commands if len(c) > 2]
    for module in (
        "tools.documentation.check_links",
        "tools.documentation.document_disposition",
        "tools.documentation.check_report_identity",
    ):
        assert modules.count(module) == 1
    assert "--check-output" in run_checks.DISPOSITION_COMMAND
    assert "--output" not in run_checks.DISPOSITION_COMMAND


def test_the_record_names_the_branch_mechanism_and_command(tmp_path: Path) -> None:
    subprocess.run(["git", "init", "-q", "-b", "topic", str(tmp_path)], check=True)

    code, record = run_driver(tmp_path, [("only", "pass")])

    assert code == 0
    assert record["record_format"] == 2
    assert record["branch"] == "topic"
    assert record["mechanism"] == "tools/verification/run_checks.py"
    assert record["command"][-2:] == ["--record", str(tmp_path / "record.json")]
    assert record["tests"] is None


def test_the_record_keeps_the_test_population_and_its_exclusions(
    tmp_path: Path,
) -> None:
    driver = tmp_path / "driver.py"
    record = tmp_path / "record.json"
    driver.write_text(
        "import sys\n"
        f"sys.path.insert(0, {str(ROOT)!r})\n"
        "from tools.verification import run_checks\n"
        "run_checks.CHECKS = (\n"
        "    ('tests', ([sys.executable, '-m', 'pytest', '-q', '-p',"
        " 'no:cacheprovider'],)),\n"
        ")\n"
        "sys.exit(run_checks.main())\n",
        encoding="utf-8",
    )
    tests = [
        "tests/jobs/test_media_key.py",
        "tests/command_line/test_youtube_challenge_solving.py",
    ]

    result = subprocess.run(
        [sys.executable, str(driver), "--record", str(record), "--", *tests],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
        timeout=300,
    )

    assert result.returncode == 0, result.stdout
    population = json.loads(record.read_text("utf-8"))["tests"]
    assert population["markexpr"] == "not windows and not network"
    assert population["populations"]["product"]["passed"] == 4
    assert population["populations"]["product"]["deselected"] == 1
    assert population["totals"]["total"] == 5
    assert population["deselected_by_condition"]["network"] == {"product": 1}
