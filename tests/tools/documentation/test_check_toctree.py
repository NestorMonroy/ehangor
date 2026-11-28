import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parents[3] / "tools" / "documentation" / "check_toctree.py"
RST_INDEX = "Inicio\n======\n\n.. toctree::\n   :maxdepth: 1\n\n%s\n"
GLOB_INDEX = "Inicio\n======\n\n.. toctree::\n   :glob:\n\n%s\n"
PAGE = "Página\n======\n"


def write(root: Path, files: dict[str, str]) -> Path:
    for name, text in files.items():
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text(text, "utf-8")
    return root


def run(root: Path, *options: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(root), *options],
        capture_output=True,
        text=True,
        check=False,
    )


def index(*entries: str) -> str:
    """Índice RST; la primera entrada queda en la línea 7."""
    return RST_INDEX % "\n".join(f"   {entry}" for entry in entries)


def test_a_fully_navigable_tree_passes(tmp_path: Path) -> None:
    root = write(
        tmp_path / "doc",
        {
            "index.rst": index("area/index"),
            "area/index.rst": index("page"),
            "area/page.rst": PAGE,
        },
    )
    result = run(root)
    assert result.returncode == 0, result.stdout
    assert "3 reachable of 3 documents" in result.stdout


def test_a_broken_entry_fails_with_its_document_and_line(tmp_path: Path) -> None:
    root = write(tmp_path, {"index.rst": index("other", "missing"), "other.rst": PAGE})
    result = run(root)
    assert result.returncode == 1
    assert "BROKEN  index.rst:8: missing" in result.stdout


def test_a_document_outside_every_toctree_is_an_orphan(tmp_path: Path) -> None:
    root = write(tmp_path, {"index.rst": index("a"), "a.rst": PAGE, "lost.rst": PAGE})
    result = run(root)
    assert result.returncode == 1
    assert "ORPHAN  lost.rst" in result.stdout


def test_a_declared_orphan_is_reported_apart_and_does_not_fail(
    tmp_path: Path,
) -> None:
    root = write(
        tmp_path,
        {"index.rst": index(), "note.rst": ":orphan:\n\nNota\n====\n"},
    )
    result = run(root)
    assert result.returncode == 0, result.stdout
    assert "DECLARED ORPHAN  note.rst" in result.stdout
    assert "1 declared orphans" in result.stdout


def test_glob_entries_reach_every_matching_document(tmp_path: Path) -> None:
    root = write(
        tmp_path,
        {
            "index.rst": GLOB_INDEX % "   adr/*",
            "adr/adr-0001.rst": PAGE,
            "adr/adr-0002.rst": PAGE,
        },
    )
    result = run(root)
    assert result.returncode == 0, result.stdout


def test_a_glob_that_matches_nothing_is_broken(tmp_path: Path) -> None:
    root = write(tmp_path, {"index.rst": GLOB_INDEX % "   adr/*"})
    result = run(root)
    assert result.returncode == 1
    assert "BROKEN  index.rst:7: adr/*" in result.stdout


def test_a_star_without_glob_is_a_literal_name(tmp_path: Path) -> None:
    root = write(tmp_path, {"index.rst": index("adr/*"), "adr/a.rst": PAGE})
    result = run(root)
    assert result.returncode == 1
    assert "BROKEN  index.rst:7: adr/*" in result.stdout


def test_explicit_titles_are_resolved_by_their_target(tmp_path: Path) -> None:
    root = write(
        tmp_path,
        {"index.rst": index("Página <page>", "Otra <gone>"), "page.rst": PAGE},
    )
    result = run(root)
    assert result.returncode == 1
    assert "BROKEN  index.rst:8: Otra <gone>" in result.stdout
    assert "Página <page>" not in result.stdout


def test_self_and_external_entries_are_not_documents(tmp_path: Path) -> None:
    root = write(
        tmp_path,
        {"index.rst": index("self", "Sitio <https://example.com>", "mailto:a@b")},
    )
    result = run(root)
    assert result.returncode == 0, result.stdout


def test_entries_follow_sphinx_names_without_an_index_fallback(
    tmp_path: Path,
) -> None:
    root = write(tmp_path, {"index.rst": index("area"), "area/index.rst": PAGE})
    result = run(root)
    assert result.returncode == 1
    assert "BROKEN  index.rst:7: area" in result.stdout
    assert "ORPHAN  area/index.rst" in result.stdout


def test_absolute_relative_and_suffixed_entries_resolve(tmp_path: Path) -> None:
    root = write(
        tmp_path,
        {
            "index.rst": index("one/index.rst"),
            "one/index.rst": index("/two/page", "../three"),
            "two/page.rst": PAGE,
            "three.rst": PAGE,
        },
    )
    result = run(root)
    assert result.returncode == 0, result.stdout


def test_a_restructuredtext_tree_under_doc_is_checked(tmp_path: Path) -> None:
    root = write(
        tmp_path / "doc",
        {
            "index.rst": RST_INDEX % "   usage/index\n   gone",
            "usage/index.rst": "Uso\n===\n",
        },
    )
    result = run(root)
    assert result.returncode == 1
    assert "BROKEN  index.rst:8: gone" in result.stdout
    assert "2 reachable of 2 documents" in result.stdout


def test_restructuredtext_literal_blocks_are_skipped(tmp_path: Path) -> None:
    literal = "Ejemplo::\n\n   .. toctree::\n\n      nowhere\n"
    code = "\n.. code-block:: rst\n\n   .. toctree::\n\n      nowhere\n"
    root = write(tmp_path, {"index.rst": RST_INDEX % "" + literal + code})
    result = run(root)
    assert result.returncode == 0, result.stdout


def test_entries_of_an_orphan_document_are_also_checked(tmp_path: Path) -> None:
    root = write(tmp_path, {"index.rst": index(), "lost.rst": index("ghost")})
    result = run(root)
    assert result.returncode == 1
    assert "BROKEN  lost.rst:7: ghost" in result.stdout
    assert "ORPHAN  lost.rst" in result.stdout


def test_excluded_patterns_leave_the_population(tmp_path: Path) -> None:
    root = write(
        tmp_path,
        {"index.rst": index(), "drafts/one.rst": PAGE, "drafts/two.rst": PAGE},
    )
    assert run(root).returncode == 1
    result = run(root, "--exclude", "drafts/*")
    assert result.returncode == 0, result.stdout
    assert "1 reachable of 1 documents" in result.stdout


def test_markdown_is_not_part_of_the_default_population(tmp_path: Path) -> None:
    root = write(tmp_path, {"index.rst": RST_INDEX % "", "notes.md": "# n\n"})
    result = run(root)
    assert result.returncode == 0, result.stdout
    assert "1 reachable of 1 documents" in result.stdout


def test_a_suffix_option_sets_the_population(tmp_path: Path) -> None:
    root = write(tmp_path, {"index.rst": RST_INDEX % "", "notes.txt": "n\n"})
    result = run(root, "--suffix", ".rst", "--suffix", ".txt")
    assert result.returncode == 1
    assert "ORPHAN  notes.txt" in result.stdout


def test_another_root_document_can_be_declared(tmp_path: Path) -> None:
    root = write(tmp_path, {"contents.rst": index("a"), "a.rst": PAGE})
    assert run(root).returncode == 2
    assert run(root, "--root-document", "contents").returncode == 0


@pytest.mark.parametrize(
    ("files", "message"),
    [
        ({}, "REFUSED: empty population"),
        ({"notes.md": "# n\n"}, "REFUSED: empty population"),
        ({"page.rst": PAGE}, "REFUSED: root document not found: index"),
    ],
)
def test_without_a_population_or_root_document_there_is_no_verdict(
    tmp_path: Path, files: dict[str, str], message: str
) -> None:
    root = tmp_path / "doc"
    root.mkdir()
    write(root, files)
    result = run(root)
    assert result.returncode == 2
    assert message in result.stdout
    assert "reachable" not in result.stdout


def test_a_missing_root_is_refused(tmp_path: Path) -> None:
    result = run(tmp_path / "does-not-exist")
    assert result.returncode == 2
    assert "REFUSED: documentation root not found" in result.stdout
