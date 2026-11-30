"""El verificador de manifiestos del Persistent Agent Workspace (1.4.3, §201).

Cada prueba construye un repositorio mínimo en una carpeta temporal, con una
carpeta de actividad válida, le aplica **un** defecto y ejecuta el verificador
como lo ejecutaría una persona, con su código de salida. La configuración
válida debe pasar y cada defecto debe hacerla fallar: si el verificador
aceptara cualquier cosa, las pruebas de fallo lo detectarían; si rechazara
cualquier cosa, lo detectaría la de la configuración válida. Los SHA-256 se
calculan en la prueba a partir de los bytes que escribe, no del verificador.
"""

import hashlib
import json
import os
import subprocess
import sys
from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest

ROOT = Path(__file__).resolve().parents[3]
SCRIPT = b"print('reproduce')\n"
FINDING = b"# Hallazgos\n\n## Frontera\n\nNada pendiente.\n"


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def valid_manifest(activity: str = "sample-activity") -> dict[str, Any]:
    return {
        "activity": activity,
        "objective": "Objetivo literal de la asignación",
        "provenance": {"instruction": "1.4.3", "execution": "RUN-1.4.3"},
        "reproduction": ["scripts/run.py"],
        "limitations": ["No se repitió la medición"],
        "target_authorities": ["doc/index.rst"],
        "integration": {"state": "INTEGRATED", "commit": "abc1234"},
        "disposition": "PRESERVED_AS_EVIDENCE",
        "artifacts": [
            {
                "path": "scripts/run.py",
                "sha256": digest(SCRIPT),
                "kind": "script",
                "disposition": "PRESERVED_AS_EVIDENCE",
            },
            {
                "path": "findings/result.md",
                "sha256": digest(FINDING),
                "kind": "finding",
                "disposition": "PRESERVED_AS_EVIDENCE",
            },
        ],
    }


def write_manifest(folder: Path, manifest: dict[str, Any]) -> None:
    (folder / "manifest.json").write_text(json.dumps(manifest, indent=2), "utf-8")


def make_repository(root: Path) -> Path:
    (root / "doc").mkdir(parents=True)
    (root / "doc" / "index.rst").write_text("Índice\n======\n", "utf-8")
    folder = root / ".agents" / "workspace" / "sample-activity"
    (folder / "scripts").mkdir(parents=True)
    (folder / "findings").mkdir()
    (folder / "README.md").write_text("# sample-activity\n", "utf-8")
    (folder / "scripts" / "run.py").write_bytes(SCRIPT)
    (folder / "findings" / "result.md").write_bytes(FINDING)
    write_manifest(folder, valid_manifest())
    return folder


def run(repository: Path, *options: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [
            sys.executable,
            "-m",
            "tools.governance.check_agent_workspace",
            "--repository",
            str(repository),
            *options,
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )


def edit(folder: Path, change: Callable[[dict[str, Any]], None]) -> None:
    manifest = json.loads((folder / "manifest.json").read_text("utf-8"))
    change(manifest)
    write_manifest(folder, manifest)


def git(repository: Path, *arguments: str) -> str:
    environment = {
        **os.environ,
        "GIT_AUTHOR_NAME": "Test",
        "GIT_AUTHOR_EMAIL": "test@example.invalid",
        "GIT_COMMITTER_NAME": "Test",
        "GIT_COMMITTER_EMAIL": "test@example.invalid",
    }
    return subprocess.run(
        ["git", "-C", str(repository), "-c", "core.hooksPath=/dev/null", *arguments],
        capture_output=True,
        text=True,
        check=True,
        env=environment,
    ).stdout.strip()


def commit_all(repository: Path, message: str) -> str:
    git(repository, "add", "-A")
    git(repository, "commit", "-q", "-m", message)
    return git(repository, "rev-parse", "--short", "HEAD")


def test_a_valid_workspace_passes(tmp_path: Path) -> None:
    make_repository(tmp_path)
    result = run(tmp_path)
    assert result.returncode == 0, result.stdout
    assert "1 folders; 2 artifacts; 0 problems; 0 undeclared files" in result.stdout


@pytest.mark.parametrize(
    "name",
    [
        "activity",
        "objective",
        "provenance",
        "reproduction",
        "limitations",
        "target_authorities",
        "integration",
        "disposition",
    ],
)
def test_a_missing_required_field_fails(tmp_path: Path, name: str) -> None:
    folder = make_repository(tmp_path)
    edit(folder, lambda manifest: manifest.pop(name))
    result = run(tmp_path)
    assert result.returncode == 1
    assert f"missing field '{name}'" in result.stdout


@pytest.mark.parametrize(
    ("change", "message"),
    [
        (lambda m: m.update(limitations=[]), "empty field 'limitations'"),
        (lambda m: m.update(limitations="text"), "limitations is not a list"),
        (lambda m: m.update(objective=""), "empty field 'objective'"),
        (lambda m: m.update(activity="other"), "differs from folder name"),
        (lambda m: m.update(disposition="KEPT"), "unknown disposition 'KEPT'"),
        (
            lambda m: m.update(integration="INTEGRATED in abc1234"),
            "integration is not an object",
        ),
        (
            lambda m: m.update(integration={"state": "MERGED", "commit": "a"}),
            "unknown integration state 'MERGED'",
        ),
        (
            lambda m: m.update(integration={"state": "INTEGRATED", "commit": None}),
            "INTEGRATED without commit",
        ),
        (
            lambda m: m["artifacts"][0].update(disposition="KEPT"),
            "unknown disposition 'KEPT'",
        ),
        (
            lambda m: m.update(not_preserved=[{"origin": "/tmp/x"}]),
            "unknown not_preserved disposition 'None'",
        ),
        (
            lambda m: m.update(not_preserved=[{"see": "missing.tsv"}]),
            "not_preserved reference not found",
        ),
        (
            lambda m: m.update(reproduction=["run it with python"]),
            "reproduction path not found",
        ),
        (lambda m: m.update(reproduction=[]), "reproduction is empty but"),
        (
            lambda m: m.update(outputs=m.pop("artifacts")),
            "key 'outputs' outside §19.5",
        ),
        (
            lambda m: m["artifacts"][1].pop("sha256"),
            "no sha256 and not NOT_RECOVERED",
        ),
        (
            lambda m: m["artifacts"].append(dict(m["artifacts"][0])),
            "declared twice",
        ),
    ],
)
def test_a_contract_defect_fails(
    tmp_path: Path, change: Callable[[dict[str, Any]], None], message: str
) -> None:
    folder = make_repository(tmp_path)
    edit(folder, change)
    result = run(tmp_path)
    assert result.returncode == 1
    assert message in result.stdout


def test_an_altered_artifact_fails_by_hash(tmp_path: Path) -> None:
    folder = make_repository(tmp_path)
    (folder / "scripts" / "run.py").write_bytes(SCRIPT + b"# altered\n")
    result = run(tmp_path)
    assert result.returncode == 1
    assert "scripts/run.py: sha256 differs from manifest" in result.stdout


def test_an_absent_artifact_fails(tmp_path: Path) -> None:
    folder = make_repository(tmp_path)
    (folder / "findings" / "result.md").unlink()
    result = run(tmp_path)
    assert result.returncode == 1
    assert "findings/result.md: declared artifact not found" in result.stdout


def test_a_folder_without_manifest_fails(tmp_path: Path) -> None:
    make_repository(tmp_path)
    other = tmp_path / ".agents" / "workspace" / "other-activity"
    other.mkdir()
    (other / "README.md").write_text("# other\n", "utf-8")
    result = run(tmp_path)
    assert result.returncode == 1
    assert "other-activity: manifest.json not found" in result.stdout


def test_a_folder_without_readme_fails(tmp_path: Path) -> None:
    folder = make_repository(tmp_path)
    (folder / "README.md").unlink()
    result = run(tmp_path)
    assert result.returncode == 1
    assert "sample-activity: README.md not found" in result.stdout


def test_a_manifest_that_is_not_json_fails(tmp_path: Path) -> None:
    folder = make_repository(tmp_path)
    (folder / "manifest.json").write_text("{not json", "utf-8")
    result = run(tmp_path)
    assert result.returncode == 1
    assert "manifest.json is not valid JSON" in result.stdout


def test_a_not_recovered_entry_without_hash_passes(tmp_path: Path) -> None:
    folder = make_repository(tmp_path)
    edit(
        folder,
        lambda m: m["artifacts"].append(
            {"path": "lost/model.bin", "disposition": "NOT_RECOVERED"}
        ),
    )
    assert run(tmp_path).returncode == 0


def test_an_undeclared_file_is_reported_without_failing(tmp_path: Path) -> None:
    folder = make_repository(tmp_path)
    (folder / "findings" / "notes.md").write_text("notas\n", "utf-8")
    (folder / "assignment.md").write_text("# Asignación\n", "utf-8")
    result = run(tmp_path)
    assert result.returncode == 0
    assert "sample-activity: undeclared file findings/notes.md" in result.stdout
    assert "assignment.md" not in result.stdout


def test_an_artifact_relative_to_the_repository_is_resolved(tmp_path: Path) -> None:
    folder = make_repository(tmp_path)
    data = (tmp_path / "doc" / "index.rst").read_bytes()
    edit(
        folder,
        lambda m: m["artifacts"].append(
            {
                "path": "doc/index.rst",
                "sha256": digest(data),
                "disposition": "INTEGRATED",
            }
        ),
    )
    assert run(tmp_path).returncode == 0
    (tmp_path / "doc" / "index.rst").write_text("cambiado\n", "utf-8")
    assert run(tmp_path).returncode == 1


def test_a_workspace_without_folders_is_refused(tmp_path: Path) -> None:
    (tmp_path / ".agents" / "workspace").mkdir(parents=True)
    result = run(tmp_path)
    assert result.returncode == 2
    assert "REFUSED" in result.stdout


def git_repository(tmp_path: Path) -> tuple[Path, str]:
    folder = make_repository(tmp_path)
    git(tmp_path, "init", "-q")
    first = commit_all(tmp_path, "Add the workspace")
    edit(
        folder, lambda m: m.update(integration={"state": "INTEGRATED", "commit": first})
    )
    commit_all(tmp_path, "Record the integration commit")
    return folder, first


def test_with_git_an_integrated_hash_is_checked_against_history(
    tmp_path: Path,
) -> None:
    folder, first = git_repository(tmp_path)
    data = (tmp_path / "doc" / "index.rst").read_bytes()
    entry = {
        "path": "doc/index.rst",
        "sha256_at_integration": digest(data),
        "integrated_in": first,
        "disposition": "INTEGRATED",
    }
    edit(folder, lambda m: m["artifacts"].append(entry))
    (tmp_path / "doc" / "index.rst").write_text("cambiado después\n", "utf-8")
    assert run(tmp_path, "--git").returncode == 0
    edit(folder, lambda m: m["artifacts"][-1].update(sha256_at_integration="0" * 64))
    result = run(tmp_path, "--git")
    assert result.returncode == 1
    assert f"sha256_at_integration differs at {first}:doc/index.rst" in result.stdout


def test_with_git_an_unknown_integration_commit_fails(tmp_path: Path) -> None:
    folder, _ = git_repository(tmp_path)
    assert run(tmp_path, "--git").returncode == 0
    edit(
        folder,
        lambda m: m.update(integration={"state": "INTEGRATED", "commit": "0" * 40}),
    )
    result = run(tmp_path, "--git")
    assert result.returncode == 1
    assert "integration commit not found" in result.stdout


def test_with_a_baseline_a_deleted_folder_fails(tmp_path: Path) -> None:
    folder, first = git_repository(tmp_path)
    other = folder.parent / "other-activity"
    other.mkdir()
    (other / "README.md").write_text("# other\n", "utf-8")
    manifest = {**valid_manifest("other-activity"), "artifacts": []}
    manifest.update(
        reproduction=[], integration={"state": "INTEGRATED", "commit": first}
    )
    write_manifest(other, manifest)
    baseline = commit_all(tmp_path, "Add another activity")
    assert run(tmp_path, "--baseline", baseline).returncode == 0
    for path in sorted(other.rglob("*"), reverse=True):
        path.rmdir() if path.is_dir() else path.unlink()
    other.rmdir()
    assert run(tmp_path).returncode == 0
    result = run(tmp_path, "--baseline", baseline)
    assert result.returncode == 1
    assert f"other-activity: folder present at {baseline} is missing" in result.stdout


def test_with_a_baseline_a_removed_entry_fails(tmp_path: Path) -> None:
    folder, _ = git_repository(tmp_path)
    baseline = git(tmp_path, "rev-parse", "--short", "HEAD")
    (folder / "findings" / "result.md").unlink()
    edit(folder, lambda m: m["artifacts"].pop())
    assert run(tmp_path).returncode == 0
    result = run(tmp_path, "--baseline", baseline)
    assert result.returncode == 1
    assert "artifact findings/result.md declared at" in result.stdout
