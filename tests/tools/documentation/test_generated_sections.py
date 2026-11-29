"""Secciones generadas entre marcas de un documento RST (instrucción 1.2.0, §97).

La salida en Markdown se retiró en la 1.4.0 (§130): los casos de escritura,
idempotencia y marcas que faltan se comprueban sobre documentos RST.
"""

from pathlib import Path

import pytest

from tools.documentation.generated_sections import (
    GeneratedTable,
    UnsupportedOutputError,
    View,
    generated_section_problems,
    markers,
    render_view,
    require_rst,
    view_problems,
)
from tools.documentation.rst_reader import read_rst

DOCUMENT = """=========
Documento
=========

Texto propio.

.. vista:start

viejo

.. vista:end

Más texto propio.
"""
EXPECTED = ".. list-table::\n\n   * - nuevo\n     - 2"


def test_an_outdated_section_is_reported_without_writing(tmp_path: Path) -> None:
    (tmp_path / "d.rst").write_text(DOCUMENT, "utf-8")

    problems = generated_section_problems(
        tmp_path, Path("d.rst"), markers("vista"), EXPECTED, write=False
    )

    assert problems == ["d.rst: vista is out of date (run with --write)"]
    assert (tmp_path / "d.rst").read_text("utf-8") == DOCUMENT


def test_writing_changes_only_the_section_and_is_idempotent(tmp_path: Path) -> None:
    path = tmp_path / "d.rst"
    path.write_text(DOCUMENT, "utf-8")

    assert (
        generated_section_problems(
            tmp_path, Path("d.rst"), markers("vista"), EXPECTED, write=True
        )
        == []
    )
    first = path.read_text("utf-8")
    generated_section_problems(
        tmp_path, Path("d.rst"), markers("vista"), EXPECTED, write=True
    )

    assert path.read_text("utf-8") == first
    assert first.startswith("=========\nDocumento\n=========\n\nTexto propio.\n\n")
    assert ".. vista:start\n\n.. list-table::" in first
    assert first.endswith("     - 2\n\n.. vista:end\n\nMás texto propio.\n")
    assert "nuevo" in first and "viejo" not in first


def test_missing_markers_are_a_problem_even_when_writing(tmp_path: Path) -> None:
    text = "=============\nSin marcadores\n=============\n"
    (tmp_path / "d.rst").write_text(text, "utf-8")

    problems = generated_section_problems(
        tmp_path, Path("d.rst"), markers("vista"), EXPECTED, write=True
    )

    assert problems == ["d.rst: missing vista markers"]
    assert (tmp_path / "d.rst").read_text("utf-8") == text


VIEW = View(
    (
        "Total: **2**.",
        GeneratedTable(("A", "Ruta"), (("x", "`a|b`"), ("**y**", ""))),
    )
)


def test_a_view_renders_as_a_list_table() -> None:
    assert render_view(VIEW) == (
        "Total: **2**.\n\n.. list-table::\n   :header-rows: 1\n   :widths: auto\n\n"
        "   * - A\n     - Ruta\n   * - x\n     - ``a|b``\n   * - **y**\n     -"
    )


def test_an_rst_view_is_written_between_comment_markers_and_read_back(
    tmp_path: Path,
) -> None:
    path = tmp_path / "doc.rst"
    path.write_text(DOCUMENT, "utf-8")

    problems = view_problems(tmp_path, Path("doc.rst"), "vista", VIEW, write=True)
    written = path.read_text("utf-8")

    assert problems == []
    assert written.startswith("=========\nDocumento") and "viejo" not in written
    assert written.endswith(".. vista:end\n\nMás texto propio.\n")
    assert view_problems(tmp_path, Path("doc.rst"), "vista", VIEW, write=False) == []
    table = read_rst(written, path).regions["vista"][0]
    assert table.cells() == [["x", "a|b"], ["y", ""]]
    assert markers("vista") == (".. vista:start", ".. vista:end")


def test_a_view_is_not_written_into_a_markdown_document(tmp_path: Path) -> None:
    (tmp_path / "d.md").write_text("# D\n\n<!-- vista:start -->\n<!-- vista:end -->\n")

    with pytest.raises(UnsupportedOutputError, match=r"written in \.rst"):
        view_problems(tmp_path, Path("d.md"), "vista", VIEW, write=True)
    with pytest.raises(UnsupportedOutputError):
        require_rst(Path("out.md"))
    require_rst(Path("out.rst"))
