"""Enlaces, anclas, etiquetas y términos de la raíz RST y de README.md.

La raíz documental es solo reStructuredText desde la 1.4.0 (ADR-0040): un
Markdown dentro de ella es un problema; README.md sigue en Markdown.
"""

import subprocess
import sys
from pathlib import Path

import pytest

MODULE = "tools.documentation.check_links"


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def check(
    root: Path, documentation: str = "docs/source"
) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [
            *(sys.executable, "-m", MODULE, "--root", str(root)),
            *("--documentation-root", documentation),
        ],
        capture_output=True,
        text=True,
        check=False,
        timeout=60,
    )


RST_INDEX = """.. _index:

======
Inicio
======

Ver :ref:`la otra <other>`, :doc:`other` y :term:`job`.

.. glossary::

   job
      Una descarga.
"""
RST_OTHER = """.. _other:

====
Otra
====

Volver a :doc:`/index`.
"""


@pytest.fixture
def repository(tmp_path: Path) -> Path:
    """Raíz anterior a la 1.3.0, para probar la raíz configurable."""
    write(tmp_path / "README.md", "# Proyecto\n\n[Inicio](docs/source/index.rst)\n")
    write(tmp_path / "docs/source/index.rst", RST_INDEX)
    write(tmp_path / "docs/source/other.rst", RST_OTHER)
    return tmp_path


@pytest.fixture
def rst_repository(tmp_path: Path) -> Path:
    write(tmp_path / "README.md", "# Proyecto\n\n[Inicio](doc/index.rst)\n")
    write(tmp_path / "doc/index.rst", RST_INDEX)
    write(tmp_path / "doc/other.rst", RST_OTHER)
    return tmp_path


def test_valid_links_pass(repository: Path) -> None:
    result = check(repository)

    assert result.returncode == 0, result.stdout
    assert "links: 0 broken" in result.stdout


@pytest.mark.parametrize("documentation", ["docs/source", "doc"])
def test_a_broken_link_fails(repository: Path, documentation: str) -> None:
    if documentation == "doc":
        (repository / "docs/source").rename(repository / "doc")
        write(repository / "README.md", "# Proyecto\n")
    notes = RST_OTHER + "\n`Falta <missing.txt>`__ y `ancla <other.rst#nope>`__\n"
    write(repository / documentation / "other.rst", notes)

    result = check(repository, documentation)

    assert result.returncode == 1
    assert f"{documentation}/other.rst: missing missing.txt" in result.stdout
    assert f"{documentation}/other.rst: missing anchor other.rst#nope" in result.stdout


def test_a_markdown_document_in_the_documentation_root_fails(
    rst_repository: Path,
) -> None:
    write(rst_repository / "doc/knowledge-base/references/guide.md", "# Guía\n")

    result = check(rst_repository, "doc")

    assert result.returncode == 1
    assert (
        "doc/knowledge-base/references/guide.md: Markdown document in the"
        " documentation root" in result.stdout
    )


def test_the_build_output_is_not_part_of_the_documentation_root(
    rst_repository: Path,
) -> None:
    write(rst_repository / "doc/_build/html/_downloads/x/guide.md", "# Guía\n")
    write(rst_repository / "doc/_build/html/_sources/a.rst", ":doc:`missing`\n")

    result = check(rst_repository, "doc")

    assert result.returncode == 0, result.stdout


def test_a_broken_link_in_the_readme_fails(rst_repository: Path) -> None:
    write(rst_repository / "README.md", "# Proyecto\n\n[Falta](doc/missing.rst)\n")

    result = check(rst_repository, "doc")

    assert result.returncode == 1
    assert "README.md: missing doc/missing.rst" in result.stdout


def test_a_download_outside_the_documentation_root_is_checked(
    rst_repository: Path,
) -> None:
    write(rst_repository / "reference-material/guide.md", "# Guía\n")
    good = RST_OTHER + "\n:download:`guía <../reference-material/guide.md>`\n"
    write(rst_repository / "doc/other.rst", good)
    assert check(rst_repository, "doc").returncode == 0, check(rst_repository, "doc")

    write(rst_repository / "doc/other.rst", good.replace("guide.md", "gone.md"))
    result = check(rst_repository, "doc")

    assert result.returncode == 1
    assert "missing file ../reference-material/gone.md" in result.stdout


def test_rst_references_labels_and_terms_pass(rst_repository: Path) -> None:
    result = check(rst_repository, "doc")

    assert result.returncode == 0, result.stdout


@pytest.mark.parametrize(
    ("change", "message"),
    [
        ((":ref:`la otra <other>`", ":ref:`la otra <nope>`"), "undefined label nope"),
        ((":doc:`other`", ":doc:`missing`"), "missing document missing"),
        ((":term:`job`", ":term:`cola`"), "undefined term cola"),
    ],
)
def test_a_broken_rst_reference_fails(
    rst_repository: Path, change: tuple[str, str], message: str
) -> None:
    write(rst_repository / "doc/index.rst", RST_INDEX.replace(*change))

    result = check(rst_repository, "doc")

    assert result.returncode == 1
    assert f"doc/index.rst: {message}" in result.stdout


def test_a_label_defined_in_two_documents_fails(rst_repository: Path) -> None:
    write(rst_repository / "doc/other.rst", RST_OTHER.replace("_other:", "_index:"))

    result = check(rst_repository, "doc")

    assert result.returncode == 1
    assert "label index defined in more than one document" in result.stdout


def test_a_label_repeated_in_one_document_is_refused(rst_repository: Path) -> None:
    write(rst_repository / "doc/other.rst", RST_OTHER + "\n.. _other:\n\nTexto.\n")

    result = check(rst_repository, "doc")

    assert result.returncode == 2
    assert "REFUSED" in result.stdout


def test_a_markdown_link_to_a_converted_document_breaks(rst_repository: Path) -> None:
    write(rst_repository / "README.md", "# Proyecto\n\n[Inicio](doc/index.md)\n")

    result = check(rst_repository, "doc")

    assert result.returncode == 1
    assert "README.md: missing doc/index.md" in result.stdout


@pytest.mark.parametrize("files", [{}, {"index.md": "# Inicio\n"}])
def test_a_documentation_root_without_rst_is_refused(
    tmp_path: Path, files: dict[str, str]
) -> None:
    write(tmp_path / "README.md", "# Proyecto\n")
    (tmp_path / "docs/source").mkdir(parents=True)
    for name, text in files.items():
        write(tmp_path / "docs/source" / name, text)

    result = check(tmp_path)

    assert result.returncode == 2
    assert "no document" in result.stdout


def test_a_download_names_an_existing_file(rst_repository: Path) -> None:
    write(rst_repository / "doc/data.json", "{}\n")
    good = RST_OTHER + "\n:download:`datos <data.json>`\n"
    write(rst_repository / "doc/other.rst", good)
    assert check(rst_repository, "doc").returncode == 0

    write(rst_repository / "doc/other.rst", good.replace("data.json", "nada.json"))
    result = check(rst_repository, "doc")

    assert result.returncode == 1
    assert "doc/other.rst: missing file nada.json" in result.stdout


def test_an_anchor_from_the_readme_into_an_rst_document_is_checked(
    rst_repository: Path,
) -> None:
    write(rst_repository / "README.md", "# Proyecto\n\n[a](doc/other.rst#nope)\n")

    result = check(rst_repository, "doc")

    assert result.returncode == 1
    assert "missing anchor doc/other.rst#nope" in result.stdout


def test_a_reference_of_an_unknown_kind_is_a_problem() -> None:
    from tools.documentation.check_links import Population
    from tools.documentation.document_structure import (
        DocumentStructure,
        Reference,
    )

    document = DocumentStructure(Path("a.rst"), "rst", "")
    population = Population(Path(), [document])

    problem = population.problem(document, Reference("numref", "fig", 1))

    assert problem == "unchecked reference kind numref: fig"
