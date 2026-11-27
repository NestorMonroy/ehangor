"""Hooks de Git del proyecto: mensaje de commit y publicación con stop-on-error.

Los puntos de entrada están versionados en `.githooks/`. Git no activa hooks
al clonar ni versiona su configuración, así que cada clon los activa una vez:

    uv run python -m tools.repository.git_hooks install   # core.hooksPath
    uv run python -m tools.repository.git_hooks check     # 0 si están activos

`install` configura `core.hooksPath = .githooks` en el repositorio local: Git
ejecuta directamente los archivos versionados, sin copias que puedan quedar
desactualizadas. La ruta es relativa, así que vale para cada worktree.

Se ejecuta como módulo desde la raíz del repositorio, para que la importación
de `tools.repository.check_commit_message` sea la misma en ejecución y para mypy.

Los envoltorios de `.githooks/` llaman a este módulo:

- `commit-msg FILE`: aplica `check_commit_message.py` al mensaje tal como Git
  lo guardará (sin las líneas de comentario ni la diferencia tras la línea de
  tijera). Un mensaje inválido termina con 1 y Git no crea el commit.
- `pre-push REMOTE URL` (las referencias llegan por la entrada estándar):
  rechaza la publicación si un commit nuevo tiene un mensaje inválido, si lo
  publicado no es el HEAD que se verifica, si el árbol de trabajo tiene
  cambios, o si `tools/verification/run_checks.py` falla. Devuelve el código
  real del fallo.

El repositorio no usa Git LFS (ADR-0038): `pre-push` no encadena su hook. El
instalador retira de `.git/hooks` el stub que Git LFS deja en un clon cuando
está instalado globalmente y las copias de la versión anterior de este módulo,
que Git dejaría de ejecutar; si encuentra allí un hook ajeno, o otro
`core.hooksPath`, no activa nada y termina con 1.
"""

import os
import subprocess
import sys
from pathlib import Path

from tools.repository.check_commit_message import commit_message_problems

HOOK_NAMES = ("commit-msg", "pre-push")
HOOKS_PATH = ".githooks"
HOOK_SOURCES = Path(__file__).resolve().parents[2] / HOOKS_PATH
RUN_CHECKS = "tools.verification.run_checks"
RUN_CHECKS_PATH = "tools/verification/run_checks.py"
HOOK_MARKER = "ehangor git hook"
LFS_STUB_MARKER = "This repository is configured for Git LFS"
ZERO_SHA = "0" * 40
SCISSORS = "------------------------ >8 ------------------------"


def git(*arguments: str) -> str:
    """Salida de un comando de Git; un fallo de Git se propaga como excepción."""
    return subprocess.run(
        ["git", *arguments], check=True, capture_output=True, text=True
    ).stdout


def comment_char() -> str:
    """Carácter de comentario de Git (`core.commentChar`; `auto` usa `#`)."""
    configured = subprocess.run(
        ["git", "config", "--get", "core.commentChar"],
        check=False,
        capture_output=True,
        text=True,
    ).stdout.strip()
    return configured if configured and configured != "auto" else "#"


def message_as_committed(text: str, comment: str) -> str:
    """Mensaje sin la diferencia tras la tijera ni las líneas de comentario."""
    kept: list[str] = []
    for line in text.split("\n"):
        if line == f"{comment} {SCISSORS}":
            break
        if not line.startswith(comment):
            kept.append(line.rstrip())
    return "\n".join(kept).strip("\n") + "\n"


def commit_msg(path: Path) -> int:
    """Hook commit-msg: 0 si el mensaje cumple las convenciones; 1 si no."""
    message = message_as_committed(path.read_text(encoding="utf-8"), comment_char())
    problems = commit_message_problems(message)
    subject = message.split("\n", 1)[0]
    if problems:
        print(f"commit rejected: [{len(subject)}] {subject}: {'; '.join(problems)}")
        return 1
    return 0


def pushed_updates(lines: list[str]) -> list[tuple[str, str]]:
    """Pares (sha local, referencia remota) de las referencias que se publican."""
    updates = []
    for line in lines:
        fields = line.split()
        if len(fields) == 4 and fields[1] != ZERO_SHA:
            updates.append((fields[1], fields[2]))
    return updates


def push_problems(remote: str, updates: list[tuple[str, str]]) -> list[str]:
    """Condiciones que impiden publicar, antes de ejecutar las comprobaciones."""
    problems = []
    head = git("rev-parse", "HEAD").strip()
    for local_sha, remote_ref in updates:
        if local_sha != head:
            problems.append(
                f"{remote_ref}: pushes {local_sha[:7]}, but the checks run on"
                f" HEAD {head[:7]}; check out the commit you publish"
            )
        new_commits = git("rev-list", local_sha, "--not", f"--remotes={remote}").split()
        for commit in new_commits:
            message = git("log", "-1", "--format=%B", commit)
            found = commit_message_problems(message)
            if found:
                problems.append(f"commit {commit[:7]}: {'; '.join(found)}")
    if git("status", "--porcelain"):
        problems.append(
            "the working tree has changes; the checks would not verify HEAD"
        )
    return problems


def without_git_variables() -> dict[str, str]:
    """Entorno sin las variables GIT_* que Git exporta a sus hooks."""
    return {
        name: value for name, value in os.environ.items() if not name.startswith("GIT_")
    }


def pre_push(remote: str, lines: list[str]) -> int:
    """Hook pre-push: 0 si se puede publicar; si no, el código del fallo."""
    updates = pushed_updates(lines)
    if not updates:
        return 0
    problems = push_problems(remote, updates)
    if problems:
        print("push rejected:")
        print("\n".join(f"  - {problem}" for problem in problems))
        return 1
    checks = subprocess.run(
        [sys.executable, "-m", RUN_CHECKS],
        check=False,
        env=without_git_variables(),
    )
    if checks.returncode != 0:
        print(f"push rejected: {RUN_CHECKS_PATH} exited with {checks.returncode}")
    return checks.returncode


def configured_hooks_path() -> str:
    """Valor local de `core.hooksPath`, o cadena vacía si no está configurado."""
    return subprocess.run(
        ["git", "config", "--local", "--get", "core.hooksPath"],
        check=False,
        capture_output=True,
        text=True,
    ).stdout.strip()


def points_to_entry_points(value: str) -> bool:
    """Indica si un valor de `core.hooksPath` designa `.githooks/` del repositorio."""
    if not value:
        return False
    top_level = Path(git("rev-parse", "--show-toplevel").strip())
    return (top_level / value).resolve() == HOOK_SOURCES.resolve()


def default_hooks_directory() -> Path:
    """Directorio de hooks de Git sin `core.hooksPath` (`.git/hooks`)."""
    common = Path(git("rev-parse", "--git-common-dir").strip())
    return common / "hooks"


def legacy_hooks() -> tuple[list[Path], list[Path]]:
    """Hooks de `.git/hooks`: (copias propias o stub de Git LFS, hooks ajenos).

    Con `core.hooksPath`, Git deja de ejecutar `.git/hooks`. Las copias que
    instalaba la versión anterior de este módulo y el stub de Git LFS se pueden
    retirar; un hook ajeno dejaría de ejecutarse sin aviso, así que se informa.
    """
    directory = default_hooks_directory()
    own: list[Path] = []
    foreign: list[Path] = []
    if not directory.is_dir():
        return own, foreign
    for path in sorted(directory.iterdir()):
        if not path.is_file() or path.suffix == ".sample":
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        is_own = HOOK_MARKER in text or LFS_STUB_MARKER in text
        (own if is_own else foreign).append(path)
    return own, foreign


def install() -> int:
    """Activa `.githooks/` con `core.hooksPath`; 0 activado, 1 rehusado.

    No sustituye otro `core.hooksPath` ni deja sin efecto un hook ajeno de
    `.git/hooks`: en ambos casos informa y termina con 1 sin cambiar nada.
    """
    current = configured_hooks_path()
    if current and not points_to_entry_points(current):
        print(f"not activated: core.hooksPath is already {current!r}; merge by hand")
        return 1
    own, foreign = legacy_hooks()
    if foreign:
        for path in foreign:
            print(f"not activated: {path} would stop running; merge it by hand")
        return 1
    for path in own:
        path.unlink()
        print(f"removed superseded copy {path}")
    git("config", "--local", "core.hooksPath", HOOKS_PATH)
    print(f"activated: core.hooksPath = {HOOKS_PATH}")
    return 0


def check_installed() -> int:
    """0 si Git ejecuta los hooks de `.githooks/`; 1 si no están activados."""
    missing = [name for name in HOOK_NAMES if not (HOOK_SOURCES / name).is_file()]
    if missing:
        print(f"hook entry points missing in {HOOKS_PATH}: {', '.join(missing)}")
        return 1
    if not points_to_entry_points(configured_hooks_path()):
        print(
            f"hooks not activated (core.hooksPath is not {HOOKS_PATH}); run 'install'"
        )
        return 1
    print("hooks activated")
    return 0


def main() -> int:
    """Despacha el subcomando y devuelve su código de salida."""
    match sys.argv[1:]:
        case ["commit-msg", path]:
            return commit_msg(Path(path))
        case ["pre-push", remote, _url]:
            return pre_push(remote, sys.stdin.read().splitlines())
        case ["install"]:
            return install()
        case ["check"]:
            return check_installed()
    print(
        "usage: python -m tools.repository.git_hooks"
        " commit-msg FILE | pre-push REMOTE URL | install | check",
        file=sys.stderr,
    )
    return 2


if __name__ == "__main__":
    sys.exit(main())
