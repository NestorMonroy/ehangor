"""Enlaces, anclas, etiquetas y términos en Markdown y en RST (check_links.py).

Las tres primeras pruebas estaban en el verificador del modelo de requisitos
hasta la separación de la instrucción 1.2.1 (§77 a §81); el resto cubre las
referencias de RST.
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


@pytest.fixture
def repository(tmp_path: Path) -> Path:
    write(tmp_path / "README.md", "# Proyecto\n\n[Inicio](docs/source/index.md)\n")
    write(tmp_path / "docs/source/index.md", "# Inicio\n\n## Sección uno\n\nTexto.\n")
    return tmp_path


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
    write(
        repository / documentation / "notes.md",
        "[Falta](missing.md) y [ancla](notes.md#nope)\n",
    )

    result = check(repository, documentation)

    assert result.returncode == 1
    assert f"{documentation}/notes.md: missing missing.md" in result.stdout
    assert f"{documentation}/notes.md: missing anchor notes.md#nope" in result.stdout


def test_a_broken_link_in_third_party_material_is_reported_but_does_not_fail(
    repository: Path,
) -> None:
    write(
        repository / "docs/source/knowledge-base/references/guide.md",
        "[Falta](/glossary/case.md)\n",
    )

    result = check(repository)

    assert result.returncode == 0
    assert "third-party (not modified, not failing): 1" in result.stdout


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


def test_an_empty_documentation_root_is_refused(tmp_path: Path) -> None:
    write(tmp_path / "README.md", "# Proyecto\n")
    (tmp_path / "docs/source").mkdir(parents=True)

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


def test_a_markdown_fragment_may_name_a_project_label(rst_repository: Path) -> None:
    write(rst_repository / "doc/notes.md", "# Notas\n\n[Otra](#other) y [x](#nope)\n")

    result = check(rst_repository, "doc")

    assert result.returncode == 1
    assert "missing anchor #other" not in result.stdout
    assert "doc/notes.md: missing anchor #nope" in result.stdout


def test_myst_labels_count_as_labels(rst_repository: Path) -> None:
    write(rst_repository / "doc/notes.md", "# Notas\n\n(notes-a)=\n\n## A\n")
    write(rst_repository / "doc/other.rst", RST_OTHER + "\n:ref:`a <notes-a>`\n")
    assert check(rst_repository, "doc").returncode == 0

    write(rst_repository / "doc/notes.md", "# Notas\n\n(other)=\n\n## A\n")
    result = check(rst_repository, "doc")

    assert result.returncode == 1
    assert "label other defined in more than one document" in result.stdout


def test_an_anchor_into_an_rst_document_is_checked(rst_repository: Path) -> None:
    write(rst_repository / "doc/notes.md", "# Notas\n\n[a](other.rst#nope)\n")

    result = check(rst_repository, "doc")

    assert result.returncode == 1
    assert "missing anchor other.rst#nope" in result.stdout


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
