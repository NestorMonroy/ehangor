"""Comprueba la independencia de ejecución de ehangor en un clon (§206).

Argumento: raíz de un clon con ``.venv`` (``uv sync``). Sin modificar nada:

1. ``git grep`` de ``thyrox`` y ``/tmp/`` en ``ehangor tools tests
   pyproject.toml``, y de nombres de referencias externas en ``ehangor
   tools tests scripts .githooks pyproject.toml``; cada coincidencia se lista
   con su línea para clasificarla a mano (referencia documental o dependencia
   de ejecución).
2. Fuentes de ``uv.lock`` (``source = …``): registro, ruta o Git.
3. ``ehangor --help`` con el intérprete del entorno: código de salida y
   origen de cada módulo cargado (paquete del clon, entorno virtual,
   biblioteca estándar u otro), y si se cargó algún módulo cuyo nombre
   contiene ``thyrox``.

Escribe un JSON en la salida estándar. Uso::

    python3 -I check-runtime-independence.py <raíz-del-clon> > out.json
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

REFERENCE_NAMES = (
    "thyrox|kaupamex|smolchat|voiceblueprint|ogam|off-grid|yt-dlp-gui-clone|"
    "queued.media.downloader|reference-material|/home/|/root/|/mnt/"
)

PROBE = r"""
import contextlib, io, json, runpy, sys
sys.argv = ["ehangor", "--help"]
code = None
try:
    with contextlib.redirect_stdout(io.StringIO()):
        runpy.run_module("ehangor", run_name="__main__")
except SystemExit as exc:
    code = exc.code
package = PACKAGE
counts = {}
others = []
for module in list(sys.modules.values()):
    path = getattr(module, "__file__", None)
    if not path:
        continue
    if path.startswith(package):
        kind = "clone_package"
    elif path.startswith(sys.prefix):
        kind = "virtual_environment"
    elif path.startswith(sys.base_prefix):
        kind = "standard_library"
    else:
        kind = "other"
        others.append(path)
    counts[kind] = counts.get(kind, 0) + 1
print(json.dumps({
    "exit_code": code,
    "module_origins": counts,
    "other_paths": sorted(others),
    "thyrox_module_loaded": any("thyrox" in n.lower() for n in sys.modules),
}))
"""


def grep(root: Path, pattern: str, paths: list[str]) -> list[str]:
    """Devuelve las líneas de ``git grep -n -i -E`` (vacía si no hay)."""
    result = subprocess.run(
        ["git", "-C", str(root), "grep", "-n", "-i", "-E", pattern, "--", *paths],
        capture_output=True,
        text=True,
        check=False,
    )
    return [line[:220] for line in result.stdout.splitlines()]


def lock_sources(root: Path) -> dict[str, int]:
    """Cuenta las fuentes de ``uv.lock`` por tipo."""
    counts: dict[str, int] = {}
    text = (root / "uv.lock").read_text(encoding="utf-8")
    for match in re.finditer(r"source = \{ (\w+) = ", text):
        counts[match.group(1)] = counts.get(match.group(1), 0) + 1
    return counts


def help_probe(root: Path) -> dict[str, object]:
    """Ejecuta ``ehangor --help`` y devuelve el origen de los módulos."""
    python = root / ".venv/bin/python"
    package = str(root / "ehangor")
    result = subprocess.run(
        [str(python), "-I", "-c", PROBE.replace("PACKAGE", repr(package))],
        capture_output=True,
        text=True,
        check=True,
        cwd=root,
    )
    return json.loads(result.stdout)


def main() -> int:
    """Escribe el informe de independencia."""
    root = Path(sys.argv[1]).resolve()
    report = {
        "grep_thyrox_tmp": grep(
            root, "thyrox|/tmp/", ["ehangor", "tools", "tests", "pyproject.toml"]
        ),
        "grep_reference_names": grep(
            root,
            REFERENCE_NAMES,
            ["ehangor", "tools", "tests", "scripts", ".githooks", "pyproject.toml"],
        ),
        "uv_lock_sources": lock_sources(root),
        "help_probe": help_probe(root),
    }
    json.dump(report, sys.stdout, ensure_ascii=False, indent=1)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
