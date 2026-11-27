"""Pruebas negativas de stop-on-error en commits, comprobaciones y publicación.

Cada prueba trabaja en un repositorio temporal con un remoto desnudo local y un
`tools/verification/run_checks.py` sustituto cuyo código de salida decide la
prueba; nunca toca el repositorio del proyecto ni su remoto.
"""

import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
REPOSITORY_TOOLS = ROOT / "tools" / "repository"
HOOKS = ROOT / ".githooks"
VALID = "Add the first file\n\nExplain why the file exists.\n"
INVALID = "add the first file.\n\nExplain why.\n"
STUB_CHECKS = """import sys
from pathlib import Path
exit_file = Path("checks_exit_code")
code = int(exit_file.read_text()) if exit_file.exists() else 0
Path("checks_ran").write_text("yes")
for number in range(5000):
    print(f"line {number} of a long verification output")
sys.exit(code)
"""

pytestmark = pytest.mark.skipif(
    any(shutil.which(tool) is None for tool in ("git", "uv", "sh")),
    reason="needs git, uv and sh",
)


def clean_environment() -> dict[str, str]:
    """Entorno sin variables GIT_* heredadas y con una identidad de prueba."""
    environment = {
        name: value for name, value in os.environ.items() if not name.startswith("GIT_")
    }
    for role in ("AUTHOR", "COMMITTER"):
        environment[f"GIT_{role}_NAME"] = "Test"
        environment[f"GIT_{role}_EMAIL"] = "test@example.invalid"
    return environment


def run(
    repository: Path, *command: str, stdin: str | None = None
) -> subprocess.CompletedProcess[str]:
    """Ejecuta un comando en el repositorio temporal sin enmascarar su código."""
    return subprocess.run(
        command,
        cwd=repository,
        env=clean_environment(),
        input=stdin,
        capture_output=True,
        text=True,
        check=False,
        timeout=120,
    )


def head(repository: Path, reference: str = "HEAD") -> str:
    """SHA de una referencia, o cadena vacía si no existe."""
    result = run(repository, "git", "rev-parse", "--verify", "--quiet", reference)
    return result.stdout.strip()


@pytest.fixture
def repository(tmp_path: Path) -> Path:
    """Clon de trabajo con los hooks instalados y un remoto desnudo `origin`."""
    remote = tmp_path / "remote.git"
    work = tmp_path / "work"
    subprocess.run(
        ["git", "init", "-q", "--bare", "-b", "main", str(remote)],
        check=True,
        env=clean_environment(),
    )
    subprocess.run(
        ["git", "init", "-q", "-b", "main", str(work)],
        check=True,
        env=clean_environment(),
    )
    (work / "tools" / "repository").mkdir(parents=True)
    (work / "tools" / "verification").mkdir(parents=True)
    (work / ".githooks").mkdir()
    for name in ("git_hooks.py", "check_commit_message.py"):
        shutil.copy(REPOSITORY_TOOLS / name, work / "tools" / "repository" / name)
    for name in ("commit-msg", "pre-push"):
        shutil.copy(HOOKS / name, work / ".githooks" / name)
    (work / "tools" / "verification" / "run_checks.py").write_text(
        STUB_CHECKS, encoding="utf-8"
    )
    (work / ".gitignore").write_text("checks_exit_code\nchecks_ran\n", encoding="utf-8")
    installed = run(work, sys.executable, "-m", "tools.repository.git_hooks", "install")
    assert installed.returncode == 0, installed.stdout + installed.stderr
    assert run(work, "git", "remote", "add", "origin", str(remote)).returncode == 0
    assert run(work, "git", "add", ".").returncode == 0
    first = run(
        work, "git", "commit", "-q", "-m", "Add the project scripts", "-m", "Body."
    )
    assert first.returncode == 0, first.stdout + first.stderr
    return work


def commit_file(
    repository: Path, name: str, message: str
) -> subprocess.CompletedProcess[str]:
    """Añade un archivo y lo confirma con el mensaje indicado."""
    (repository / name).write_text(name, encoding="utf-8")
    run(repository, "git", "add", name)
    message_file = repository.parent / "message.txt"
    message_file.write_text(message, encoding="utf-8")
    return run(repository, "git", "commit", "-q", "-F", str(message_file))


def test_an_invalid_message_creates_no_commit(repository: Path) -> None:
    before = head(repository)

    result = commit_file(repository, "a.txt", INVALID)

    assert result.returncode != 0
    assert "commit rejected" in result.stdout + result.stderr
    assert head(repository) == before


def test_a_valid_message_creates_the_commit(repository: Path) -> None:
    before = head(repository)

    result = commit_file(repository, "a.txt", VALID)

    assert result.returncode == 0, result.stdout + result.stderr
    assert head(repository) != before


def test_editor_comments_are_ignored_as_git_strips_them(repository: Path) -> None:
    editor = repository.parent / "editor.sh"
    editor.write_text(
        "#!/bin/sh\n{ printf 'Add from the editor\\n\\nBody.\\n'; cat \"$1\"; }"
        ' > "$1.new" && mv "$1.new" "$1"\n',
        encoding="utf-8",
    )
    editor.chmod(0o755)
    (repository / "a.txt").write_text("a", encoding="utf-8")
    run(repository, "git", "add", "a.txt")
    environment = clean_environment() | {"GIT_EDITOR": str(editor)}

    result = subprocess.run(
        ["git", "commit", "-q", "-v"],
        cwd=repository,
        env=environment,
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0, result.stdout + result.stderr


def test_a_failing_gate_stops_the_push_and_keeps_its_exit_code(
    repository: Path,
) -> None:
    (repository / "checks_exit_code").write_text("5", encoding="utf-8")

    result = run(repository, "git", "push", "-q", "origin", "main")

    assert result.returncode != 0
    assert "run_checks.py exited with 5" in result.stdout + result.stderr
    assert head(repository, "refs/remotes/origin/main") == ""
    remote = run(repository, "git", "ls-remote", "origin", "main")
    assert remote.stdout == ""


def test_a_commit_that_skipped_the_hook_cannot_be_published(repository: Path) -> None:
    (repository / "b.txt").write_text("b", encoding="utf-8")
    run(repository, "git", "add", "b.txt")
    skipped = run(
        repository, "git", "commit", "-q", "--no-verify", "-m", "bad subject."
    )
    assert skipped.returncode == 0

    result = run(repository, "git", "push", "-q", "origin", "main")

    assert result.returncode != 0
    assert "push rejected" in result.stdout
    assert not (repository / "checks_ran").exists()
    assert run(repository, "git", "ls-remote", "origin", "main").stdout == ""


def test_uncommitted_changes_block_publication(repository: Path) -> None:
    (repository / ".gitignore").write_text("changed\n", encoding="utf-8")

    result = run(repository, "git", "push", "-q", "origin", "main")

    assert result.returncode != 0
    assert "working tree has changes" in result.stdout
    assert run(repository, "git", "ls-remote", "origin", "main").stdout == ""


def test_publishing_a_commit_other_than_head_is_refused(repository: Path) -> None:
    first = head(repository)
    assert commit_file(repository, "a.txt", VALID).returncode == 0

    result = run(repository, "git", "push", "-q", "origin", f"{first}:refs/heads/main")

    assert result.returncode != 0
    assert "check out the commit you publish" in result.stdout


def test_passing_checks_allow_the_push(repository: Path) -> None:
    result = run(repository, "git", "push", "-q", "origin", "main")

    assert result.returncode == 0, result.stdout + result.stderr
    assert (repository / "checks_ran").exists()
    remote = run(repository, "git", "ls-remote", "origin", "main").stdout.split()
    assert remote[0] == head(repository)


def test_push_does_not_depend_on_git_lfs(repository: Path) -> None:
    # Un git-lfs que siempre falla delante en el PATH: si el hook lo invocara,
    # la publicación fallaría (ADR-0038).
    fake_tools = repository.parent / "fake-tools"
    fake_tools.mkdir()
    fake_lfs = fake_tools / "git-lfs"
    fake_lfs.write_text("#!/bin/sh\necho git-lfs was called >&2\nexit 3\n")
    fake_lfs.chmod(0o755)
    environment = clean_environment()
    environment["PATH"] = f"{fake_tools}{os.pathsep}{environment['PATH']}"

    result = subprocess.run(
        ["git", "push", "-q", "origin", "main"],
        cwd=repository,
        env=environment,
        capture_output=True,
        text=True,
        check=False,
        timeout=120,
    )

    assert result.returncode == 0, result.stdout + result.stderr
    assert "git-lfs was called" not in result.stderr


def hooks_path(repository: Path) -> str:
    result = run(repository, "git", "config", "--local", "--get", "core.hooksPath")
    return result.stdout.strip()


def install(repository: Path) -> subprocess.CompletedProcess[str]:
    return run(
        repository, sys.executable, "-m", "tools.repository.git_hooks", "install"
    )


def check(repository: Path) -> subprocess.CompletedProcess[str]:
    return run(repository, sys.executable, "-m", "tools.repository.git_hooks", "check")


def test_install_activates_the_versioned_entry_points(repository: Path) -> None:
    assert hooks_path(repository) == ".githooks"
    assert check(repository).returncode == 0


def test_a_clean_clone_validates_nothing_until_it_activates_the_hooks(
    repository: Path,
) -> None:
    clone = repository.parent / "clone"
    cloned = run(repository.parent, "git", "clone", "-q", str(repository), str(clone))
    assert cloned.returncode == 0, cloned.stderr
    assert check(clone).returncode == 1
    assert commit_file(clone, "a.txt", INVALID).returncode == 0

    assert install(clone).returncode == 0

    before = head(clone)
    rejected = commit_file(clone, "b.txt", INVALID)
    assert rejected.returncode != 0
    assert "commit rejected" in rejected.stdout + rejected.stderr
    assert head(clone) == before
    assert commit_file(clone, "c.txt", VALID).returncode == 0


def test_install_removes_the_git_lfs_stub_and_superseded_copies(
    repository: Path,
) -> None:
    hooks = repository / ".git" / "hooks"
    stub = hooks / "pre-push"
    stub.write_text(
        "#!/bin/sh\n# This repository is configured for Git LFS but 'git-lfs'"
        ' was not found on your path.\ngit lfs pre-push "$@"\n',
        encoding="utf-8",
    )
    copy = hooks / "commit-msg"
    shutil.copy(HOOKS / "commit-msg", copy)

    result = install(repository)

    assert result.returncode == 0, result.stdout + result.stderr
    assert not stub.exists()
    assert not copy.exists()
    assert hooks_path(repository) == ".githooks"


def test_the_check_command_reports_hooks_that_are_not_activated(
    repository: Path,
) -> None:
    run(repository, "git", "config", "--local", "--unset", "core.hooksPath")

    result = check(repository)

    assert result.returncode == 1
    assert "not activated" in result.stdout


def test_install_keeps_a_foreign_hook_and_activates_nothing(tmp_path: Path) -> None:
    work = tmp_path / "work"
    run(tmp_path, "git", "init", "-q", "-b", "main", str(work))
    (work / "tools" / "repository").mkdir(parents=True)
    for name in ("git_hooks.py", "check_commit_message.py"):
        shutil.copy(REPOSITORY_TOOLS / name, work / "tools" / "repository" / name)
    shutil.copytree(HOOKS, work / ".githooks")
    foreign = work / ".git" / "hooks" / "pre-commit"
    foreign.write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")

    result = install(work)

    assert result.returncode == 1
    assert "would stop running" in result.stdout
    assert foreign.read_text(encoding="utf-8") == "#!/bin/sh\nexit 0\n"
    assert hooks_path(work) == ""


def test_install_keeps_another_hooks_path(repository: Path) -> None:
    run(repository, "git", "config", "--local", "core.hooksPath", "elsewhere")

    result = install(repository)

    assert result.returncode == 1
    assert hooks_path(repository) == "elsewhere"
