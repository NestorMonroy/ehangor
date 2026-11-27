"""Secciones generadas entre marcadores (instrucción 1.2.0, §97)."""

from pathlib import Path

from tools.documentation.generated_sections import (
    generated_section_problems,
    marked_rows,
    markers,
)

DOCUMENT = """# Documento

Texto propio.

<!-- vista:start -->
| A | B |
|---|---|
| viejo | 1 |
<!-- vista:end -->

Más texto propio.
"""
EXPECTED = "| A | B |\n|---|---|\n| nuevo | 2 |"


def test_rows_skip_the_header_and_need_both_markers() -> None:
    assert marked_rows(DOCUMENT, "vista") == [["viejo", "1"]]
    assert marked_rows(DOCUMENT.replace("<!-- vista:end -->", ""), "vista") is None


def test_an_outdated_section_is_reported_without_writing(tmp_path: Path) -> None:
    (tmp_path / "d.md").write_text(DOCUMENT, "utf-8")

    problems = generated_section_problems(
        tmp_path, Path("d.md"), markers("vista"), EXPECTED, write=False
    )

    assert problems == ["d.md: vista is out of date (run with --write)"]
    assert (tmp_path / "d.md").read_text("utf-8") == DOCUMENT


def test_writing_changes_only_the_section_and_is_idempotent(tmp_path: Path) -> None:
    path = tmp_path / "d.md"
    path.write_text(DOCUMENT, "utf-8")

    assert (
        generated_section_problems(
            tmp_path, Path("d.md"), markers("vista"), EXPECTED, write=True
        )
        == []
    )
    first = path.read_text("utf-8")
    generated_section_problems(
        tmp_path, Path("d.md"), markers("vista"), EXPECTED, write=True
    )

    assert path.read_text("utf-8") == first
    assert first.startswith("# Documento\n\nTexto propio.\n\n<!-- vista:start -->\n")
    assert first.endswith("<!-- vista:end -->\n\nMás texto propio.\n")
    assert "| nuevo | 2 |" in first and "viejo" not in first


def test_missing_markers_are_a_problem_even_when_writing(tmp_path: Path) -> None:
    (tmp_path / "d.md").write_text("# Sin marcadores\n", "utf-8")

    problems = generated_section_problems(
        tmp_path, Path("d.md"), markers("vista"), EXPECTED, write=True
    )

    assert problems == ["d.md: missing vista markers"]
    assert (tmp_path / "d.md").read_text("utf-8") == "# Sin marcadores\n"
