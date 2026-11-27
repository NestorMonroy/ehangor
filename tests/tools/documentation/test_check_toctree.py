import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parents[3] / "tools" / "documentation" / "check_toctree.py"
MYST_INDEX = "# Inicio\n\n```{toctree}\n:maxdepth: 1\n\n%s\n```\n"
RST_INDEX = "Inicio\n======\n\n.. toctree::\n   :maxdepth: 1\n\n%s\n"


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


def myst_index(*entries: str) -> str:
    return MYST_INDEX % "\n".join(entries)


def test_a_fully_navigable_markdown_tree_passes(tmp_path: Path) -> None:
    root = write(
        tmp_path / "docs" / "source",
        {
            "index.md": myst_index("area/index"),
            "area/index.md": myst_index("page"),
            "area/page.md": "# Página\n",
        },
    )
    result = run(root)
    assert result.returncode == 0, result.stdout
    assert "3 reachable of 3 documents" in result.stdout


def test_a_broken_entry_fails_with_its_document_and_line(tmp_path: Path) -> None:
    root = write(
        tmp_path, {"index.md": myst_index("other", "missing"), "other.md": "# x\n"}
    )
    result = run(root)
    assert result.returncode == 1
    assert "BROKEN  index.md:7: missing" in result.stdout


def test_a_document_outside_every_toctree_is_an_orphan(tmp_path: Path) -> None:
    root = write(
        tmp_path,
        {"index.md": myst_index("a"), "a.md": "# a\n", "lost.md": "# lost\n"},
    )
    result = run(root)
    assert result.returncode == 1
    assert "ORPHAN  lost.md" in result.stdout


def test_a_declared_orphan_is_reported_apart_and_does_not_fail(
    tmp_path: Path,
) -> None:
    root = write(
        tmp_path,
        {
            "index.md": myst_index(),
            "page.md": "---\norphan: true\n---\n# Página\n",
            "note.rst": ":orphan:\n\nNota\n====\n",
        },
    )
    result = run(root)
    assert result.returncode == 0, result.stdout
    assert "DECLARED ORPHAN  note.rst" in result.stdout
    assert "DECLARED ORPHAN  page.md" in result.stdout
    assert "2 declared orphans" in result.stdout


def test_glob_entries_reach_every_matching_document(tmp_path: Path) -> None:
    root = write(
        tmp_path,
        {
            "index.md": "```{toctree}\n:glob:\n\nadr/*\n```\n",
            "adr/adr-0001.md": "# 1\n",
            "adr/adr-0002.md": "# 2\n",
        },
    )
    result = run(root)
    assert result.returncode == 0, result.stdout


def test_a_glob_that_matches_nothing_is_broken(tmp_path: Path) -> None:
    root = write(tmp_path, {"index.md": "```{toctree}\n:glob:\n\nadr/*\n```\n"})
    result = run(root)
    assert result.returncode == 1
    assert "BROKEN  index.md:4: adr/*" in result.stdout


def test_a_star_without_glob_is_a_literal_name(tmp_path: Path) -> None:
    root = write(tmp_path, {"index.md": myst_index("adr/*"), "adr/a.md": "# a\n"})
    result = run(root)
    assert result.returncode == 1
    assert "BROKEN  index.md:6: adr/*" in result.stdout


def test_explicit_titles_are_resolved_by_their_target(tmp_path: Path) -> None:
    root = write(
        tmp_path,
        {"index.md": myst_index("Página <page>", "Otra <gone>"), "page.md": "# p\n"},
    )
    result = run(root)
    assert result.returncode == 1
    assert "BROKEN  index.md:7: Otra <gone>" in result.stdout
    assert "Página <page>" not in result.stdout


def test_self_and_external_entries_are_not_documents(tmp_path: Path) -> None:
    root = write(
        tmp_path,
        {"index.md": myst_index("self", "Sitio <https://example.com>", "mailto:a@b")},
    )
    result = run(root)
    assert result.returncode == 0, result.stdout


def test_entries_follow_sphinx_names_without_an_index_fallback(
    tmp_path: Path,
) -> None:
    root = write(tmp_path, {"index.md": myst_index("area"), "area/index.md": "# a\n"})
    result = run(root)
    assert result.returncode == 1
    assert "BROKEN  index.md:6: area" in result.stdout
    assert "ORPHAN  area/index.md" in result.stdout


def test_absolute_relative_and_suffixed_entries_resolve(tmp_path: Path) -> None:
    root = write(
        tmp_path,
        {
            "index.md": myst_index("one/index.md"),
            "one/index.md": myst_index("/two/page", "../three"),
            "two/page.md": "# 2\n",
            "three.md": "# 3\n",
        },
    )
    result = run(root)
    assert result.returncode == 0, result.stdout


def test_a_toctree_inside_a_literal_block_is_an_example(tmp_path: Path) -> None:
    example = "````markdown\n```{toctree}\nnot-a-document\n```\n````\n"
    root = write(tmp_path, {"index.md": myst_index() + example})
    result = run(root)
    assert result.returncode == 0, result.stdout


def test_colon_fences_and_yaml_options_are_read(tmp_path: Path) -> None:
    root = write(
        tmp_path,
        {
            "index.md": ":::{toctree}\n---\nglob: true\n---\npages/*\n:::\n",
            "pages/a.md": "# a\n",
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
    root = write(
        tmp_path,
        {"index.md": myst_index(), "lost.md": myst_index("ghost")},
    )
    result = run(root)
    assert result.returncode == 1
    assert "BROKEN  lost.md:6: ghost" in result.stdout
    assert "ORPHAN  lost.md" in result.stdout


def test_excluded_patterns_leave_the_population(tmp_path: Path) -> None:
    root = write(
        tmp_path,
        {"index.md": myst_index(), "drafts/one.md": "# 1\n", "drafts/two.md": "# 2\n"},
    )
    assert run(root).returncode == 1
    result = run(root, "--exclude", "drafts/*")
    assert result.returncode == 0, result.stdout
    assert "1 reachable of 1 documents" in result.stdout


def test_a_suffix_option_limits_the_population(tmp_path: Path) -> None:
    root = write(tmp_path, {"index.rst": RST_INDEX % "", "notes.md": "# n\n"})
    result = run(root, "--suffix", ".rst")
    assert result.returncode == 0, result.stdout


def test_another_root_document_can_be_declared(tmp_path: Path) -> None:
    root = write(tmp_path, {"contents.md": myst_index("a"), "a.md": "# a\n"})
    assert run(root).returncode == 2
    assert run(root, "--root-document", "contents").returncode == 0


@pytest.mark.parametrize(
    ("files", "message"),
    [
        ({}, "REFUSED: empty population"),
        ({"notes.txt": "x\n"}, "REFUSED: empty population"),
        ({"page.md": "# p\n"}, "REFUSED: root document not found: index"),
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
