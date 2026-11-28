"""Condiciones R1, R2, R3, R6 y R15 del estándar RST (rst_standard.py, check_links).

Un documento conforme no da problemas; cada incumplimiento da el suyo y hace
que `check_links` termine con 1. Los bloques literales (plantillas) no se
examinan.
"""

import subprocess
import sys
from pathlib import Path

import pytest

from tools.documentation.rst_reader import read_rst
from tools.documentation.rst_standard import literal_lines, standard_problems

CONFORMING = """.. _index:

======
Inicio
======

:Estado: revisado.

Sección
-------

Subsección
~~~~~~~~~~

.. vista:start

.. list-table::
   :header-rows: 1

   * - A
   * - 1

.. vista:end

.. code-block:: rst

   +---+
   | x |
   +---+

   .. meta::
      :x: y
"""


def problems(text: str) -> list[str]:
    return standard_problems(read_rst(text, Path("index.rst")))


def test_a_conforming_document_has_no_problems() -> None:
    assert problems(CONFORMING) == []


@pytest.mark.parametrize(
    ("old", "new", "condition"),
    [
        ("Sección\n-------", "Sección\n~~~~~~~", "R1"),
        ("======\nInicio\n======", "Inicio\n======", "R1"),
        ("Subsección\n~~~~~~~~~~", "Subsección\n^^^^^^^^^^", "R1"),
        (":Estado: revisado.\n", "Texto.\n\n:Estado: revisado.\n", "R2"),
        ("Sección\n-------\n", "Sección\n-------\n\n.. meta::\n   :x: y\n", "R2"),
        (".. _index:\n\n", "", "R3"),
        (
            ".. list-table::\n   :header-rows: 1\n\n   * - A\n   * - 1",
            "=  =\nA  B\n=  =\n1  2\n=  =",
            "R6",
        ),
        (
            "Subsección\n~~~~~~~~~~\n",
            "Subsección\n~~~~~~~~~~\n\n+---+\n| x |\n+---+\n",
            "R15",
        ),
    ],
)
def test_each_condition_reports_its_defect(old: str, new: str, condition: str) -> None:
    assert old in CONFORMING
    found = problems(CONFORMING.replace(old, new))

    assert any(f"{condition} " in problem for problem in found), found


def test_literal_blocks_are_not_examined() -> None:
    lines = CONFORMING.split("\n")
    literal = literal_lines(lines)

    assert {i for i, line in enumerate(lines) if line.startswith("   +---+")} <= literal
    assert not any("list-table" in lines[i] for i in literal)


def test_markdown_documents_are_not_examined() -> None:
    from tools.documentation.markdown_reader import read_markdown

    assert standard_problems(read_markdown("Sin título\n", Path("a.md"))) == []


def test_check_links_fails_on_a_standard_defect(tmp_path: Path) -> None:
    (tmp_path / "README.md").write_text("# R\n", "utf-8")
    source = tmp_path / "doc"
    source.mkdir()
    (source / "index.rst").write_text(CONFORMING.replace(".. _index:\n\n", ""), "utf-8")

    result = subprocess.run(
        [
            *(sys.executable, "-m", "tools.documentation.check_links"),
            *("--root", str(tmp_path), "--documentation-root", "doc"),
        ],
        capture_output=True,
        text=True,
        check=False,
        timeout=60,
    )

    assert result.returncode == 1, result.stdout
    assert "doc/index.rst: R3 no document label before the title" in result.stdout
