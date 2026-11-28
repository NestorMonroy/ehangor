"""El SVG versionado se construye con Sphinx sin Java ni extensión (DN-08).

Construye un proyecto mínimo, con la misma forma de cita que usa la
documentación (directiva `figure` de RST junto a la fuente `.puml`), con una
ruta de búsqueda que no contiene `java` ni `dot`, y `-W`.
"""

import os
import shutil
import subprocess
import sys
from pathlib import Path

FIXTURES = Path(__file__).parent / "fixtures"
INDEX = """======
Modelo
======

.. figure:: models/job-queue.svg
   :alt: Cola y trabajos

   Cola y trabajos (fuente: ``models/job-queue.puml``).
"""


def test_versioned_svg_builds_without_java(tmp_path: Path) -> None:
    source = tmp_path / "doc"
    shutil.copytree(FIXTURES / "valid", source / "models")
    (source / "conf.py").write_text("extensions = []\n", "utf-8")
    (source / "index.rst").write_text(INDEX, "utf-8")
    output = tmp_path / "html"
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "sphinx",
            "-E",
            "-W",
            "-q",
            "-b",
            "html",
            str(source),
            str(output),
        ],
        capture_output=True,
        text=True,
        check=False,
        env={"PATH": "", "SYSTEMROOT": os.environ.get("SYSTEMROOT", "")},
    )
    assert result.returncode == 0, result.stderr
    copied = output / "_images" / "job-queue.svg"
    assert copied.read_bytes() == (FIXTURES / "valid" / "job-queue.svg").read_bytes()
    assert "_images/job-queue.svg" in (output / "index.html").read_text("utf-8")
