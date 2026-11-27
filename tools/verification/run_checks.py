"""Ejecuta las siete verificaciones del proyecto, en orden y con stop-on-error.

Cada verificación conserva su salida completa y su código de salida. Si una
falla, las siguientes no se ejecutan y el script termina con ese código, para
corregir la causa antes de seguir (sin commits, merges ni publicaciones).

Uso, desde la raíz del repositorio (Linux o Windows):

    uv run python -m tools.verification.run_checks                 # las siete
    uv run python -m tools.verification.run_checks -- -m windows   # para pytest
    uv run python -m tools.verification.run_checks --record evidencia.json

Con --record, escribe además un registro JSON de la ejecución: commit
examinado, si el árbol de trabajo estaba limpio, fecha UTC, plataforma, versión
de Python y de las herramientas, SHA-256 de uv.lock, y la orden, el código de
salida y la duración de cada verificación ejecutada, con las que no se
ejecutaron. El registro se escribe también si una verificación falla, y no
cambia el código de salida.
"""

import hashlib
import json
import platform
import subprocess
import sys
import time
from datetime import UTC, datetime
from pathlib import Path

DOCS_COMMAND = [
    "sphinx-build",
    "-E",
    "-W",
    "--keep-going",
    "-q",
    "-b",
    "html",
    "docs/source",
    "docs/build/html",
]
CHECKS: tuple[tuple[str, list[str]], ...] = (
    ("format", ["ruff", "format", "--check", "."]),
    ("lint", ["ruff", "check", "."]),
    ("types", ["mypy"]),
    ("architecture", ["lint-imports"]),
    (
        "requirements",
        [sys.executable, "-m", "tools.requirements.check_requirements_model"],
    ),
    # Construcción completa (-E: sin el entorno guardado, para que un aviso de
    # un documento sin cambios no desaparezca) y todo aviso es un error (-W).
    ("docs", DOCS_COMMAND),
    ("tests", ["pytest"]),
)


TOOLS = ("ruff", "mypy", "import-linter", "sphinx", "furo", "myst-parser", "pytest")


def git_output(*arguments: str) -> str | None:
    """Salida de una orden de git en el directorio actual, o None si falla."""
    try:
        result = subprocess.run(
            ["git", *arguments], capture_output=True, text=True, check=False
        )
    except OSError:
        return None
    return result.stdout.strip() if result.returncode == 0 else None


def tool_versions() -> dict[str, str | None]:
    """Versión instalada de cada herramienta de verificación, o None."""
    from importlib import metadata

    versions: dict[str, str | None] = {}
    for tool in TOOLS:
        try:
            versions[tool] = metadata.version(tool)
        except metadata.PackageNotFoundError:
            versions[tool] = None
    return versions


def write_record(
    path: str, results: list[tuple[str, list[str], int, float]], exit_code: int
) -> None:
    """Escribe el registro JSON de una ejecución de las verificaciones."""
    status = git_output("status", "--porcelain")
    lock = Path("uv.lock")
    record = {
        "commit": git_output("rev-parse", "HEAD"),
        "worktree_clean": None if status is None else status == "",
        "date_utc": datetime.now(UTC).isoformat(timespec="seconds"),
        "platform": platform.platform(),
        "python": platform.python_version(),
        "tools": tool_versions(),
        "uv_lock_sha256": (
            hashlib.sha256(lock.read_bytes()).hexdigest() if lock.is_file() else None
        ),
        "checks": [
            {
                "name": name,
                "command": command,
                "exit_code": code,
                "seconds": round(seconds, 1),
            }
            for name, command, code, seconds in results
        ],
        "not_run": [name for name, _ in CHECKS[len(results) :]],
        "exit_code": exit_code,
    }
    Path(path).write_text(
        json.dumps(record, indent=2, ensure_ascii=False) + "\n", "utf-8"
    )


def main() -> int:
    """Ejecuta las verificaciones y devuelve el código de la primera que falle."""
    own = sys.argv[1 : sys.argv.index("--")] if "--" in sys.argv else sys.argv[1:]
    record = own[own.index("--record") + 1] if "--record" in own[:-1] else None
    pytest_arguments = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    results: list[tuple[str, list[str], int, float]] = []
    for name, command in CHECKS:
        if name == "tests":
            command = [*command, *pytest_arguments]
        print(f"\n=== {name}: {' '.join(command)}", flush=True)
        started = time.monotonic()
        return_code = subprocess.run(command, check=False).returncode
        results.append((name, command, return_code, time.monotonic() - started))
        if return_code != 0:
            break
    print("\n=== summary")
    for name, _, return_code, seconds in results:
        verdict = "PASSED" if return_code == 0 else f"FAILED (exit code {return_code})"
        print(f"{name:<13} {verdict:<26} {seconds:6.1f} s")
    skipped = [name for name, _ in CHECKS[len(results) :]]
    if skipped:
        print(f"not run (stop-on-error): {', '.join(skipped)}")
    exit_code = next((code for _, _, code, _ in results if code != 0), 0)
    if record:
        write_record(record, results, exit_code)
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
