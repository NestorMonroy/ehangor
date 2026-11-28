"""La verificación `docs` detecta los errores de la documentación (§52 y §53).

Cada prueba construye una documentación mínima en una carpeta temporal con la
configuración real (`doc/conf.py`) y el mismo comando que ejecuta
`tools/verification/run_checks.py`, y comprueba su código de salida.
"""

import os
import shutil
import subprocess
from pathlib import Path

import pytest

from tools.documentation.layout import DOCUMENTATION_ROOT
from tools.verification import run_checks

ROOT = Path(__file__).resolve().parents[2]

pytestmark = pytest.mark.skipif(
    shutil.which("sphinx-build") is None, reason="needs sphinx-build"
)


def build(
    tmp_path: Path, documents: dict[str, str], documentation: Path = DOCUMENTATION_ROOT
) -> subprocess.CompletedProcess[str]:
    """Construye una documentación con los documentos dados y la configuración real."""
    source = tmp_path / documentation
    source.mkdir(parents=True)
    shutil.copy(ROOT / DOCUMENTATION_ROOT / "conf.py", source / "conf.py")
    command = [
        documentation.as_posix() if part == DOCUMENTATION_ROOT.as_posix() else part
        for part in run_checks.DOCS_COMMAND
    ]
    for name, text in documents.items():
        path = source / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    environment = os.environ | {"PYTHONPATH": str(ROOT)}
    return subprocess.run(
        command,
        cwd=tmp_path,
        env=environment,
        capture_output=True,
        text=True,
        check=False,
        timeout=300,
    )


INDEX = """.. _index:

======
Inicio
======

Ver :ref:`la sección <other-seccion-uno>`.

.. toctree::

   other
"""
OTHER = """.. _other:

====
Otra
====

.. _other-seccion-uno:

Sección uno
-----------

Texto.
"""


def test_a_coherent_documentation_builds() -> None:
    assert "docs" in dict(run_checks.CHECKS)


@pytest.mark.parametrize("documentation", [DOCUMENTATION_ROOT, Path("docs/source")])
def test_a_valid_link_and_anchor_build(tmp_path: Path, documentation: Path) -> None:
    result = build(tmp_path, {"index.rst": INDEX, "other.rst": OTHER}, documentation)

    assert result.returncode == 0, result.stdout + result.stderr
    assert (tmp_path / "doc/_build/html/other.html").is_file()


def test_the_build_command_uses_the_single_documentation_root() -> None:
    assert DOCUMENTATION_ROOT.as_posix() in run_checks.DOCS_COMMAND


def test_a_missing_document_in_a_toctree_fails(tmp_path: Path) -> None:
    index = INDEX.replace("   other\n", "   other\n   missing\n")

    result = build(tmp_path, {"index.rst": index, "other.rst": OTHER})

    assert result.returncode != 0
    assert "nonexisting document" in result.stderr


def test_a_broken_anchor_fails(tmp_path: Path) -> None:
    index = INDEX.replace("other-seccion-uno>", "other-seccion-dos>")

    result = build(tmp_path, {"index.rst": index, "other.rst": OTHER})

    assert result.returncode != 0
    assert "other-seccion-dos" in result.stderr


def test_a_document_outside_every_toctree_fails(tmp_path: Path) -> None:
    orphan = "========\nHuérfano\n========\n"
    documents = {"index.rst": INDEX, "other.rst": OTHER, "orphan.rst": orphan}

    result = build(tmp_path, documents)

    assert result.returncode != 0
    assert "isn't included in any toctree" in result.stderr


def test_a_broken_link_in_the_former_third_party_folder_fails(tmp_path: Path) -> None:
    index = INDEX.replace(
        "   other\n", "   other\n   knowledge-base/references/index\n"
    )
    guide = "====\nGuía\n====\n\nVer :doc:`missing`.\n"

    result = build(
        tmp_path,
        {
            "index.rst": index,
            "other.rst": OTHER,
            "knowledge-base/references/index.rst": guide,
        },
    )

    assert result.returncode != 0
    assert "missing" in result.stderr


def test_a_broken_link_in_own_material_fails(tmp_path: Path) -> None:
    index = INDEX.replace(":ref:`la sección <other-seccion-uno>`", ":doc:`missing`")

    result = build(tmp_path, {"index.rst": index, "other.rst": OTHER})

    assert result.returncode != 0
    assert "missing" in result.stderr


def test_a_download_outside_the_documentation_root_builds(tmp_path: Path) -> None:
    (tmp_path / "reference-material").mkdir()
    (tmp_path / "reference-material/guide.md").write_text("# Guía\n", "utf-8")
    other = OTHER + "\n:download:`guía <../reference-material/guide.md>`\n"

    result = build(tmp_path, {"index.rst": INDEX, "other.rst": other})

    assert result.returncode == 0, result.stdout + result.stderr
    copies = list((tmp_path / "doc/_build/html/_downloads").rglob("guide.md"))
    assert [c.read_text("utf-8") for c in copies] == ["# Guía\n"]


def test_a_missing_download_fails(tmp_path: Path) -> None:
    other = OTHER + "\n:download:`guía <../reference-material/gone.md>`\n"

    result = build(tmp_path, {"index.rst": INDEX, "other.rst": other})

    assert result.returncode != 0
    assert "gone.md" in result.stderr


# Construcción RST (instrucción 1.2.1, §75): la configuración real lee `.rst`, y
# el fixture del modelo de requisitos en RST se construye con raíz `doc`, en
# una carpeta temporal (no existe `doc/` en el repositorio).
RST_FIXTURE = ROOT / "tests/tools/requirements/fixtures/rst/doc"
RST_INDEX = """.. _index:

======
Inicio
======

:Responsabilidad: índice.
:Estado: prueba.

Ver :ref:`la otra <other>` y :term:`job`.

.. toctree::
   :maxdepth: 1

   other

.. glossary::

   job
      Una descarga.
"""
RST_OTHER = """.. _other:

====
Otra
====

.. note::

   Aviso.
"""


def fixture_documents() -> dict[str, str]:
    return {
        path.relative_to(RST_FIXTURE).as_posix(): path.read_text("utf-8")
        for path in RST_FIXTURE.rglob("*")
        if path.is_file()
    }


def test_the_configuration_reads_only_rst() -> None:
    namespace: dict[str, object] = {
        "__file__": str(ROOT / DOCUMENTATION_ROOT / "conf.py")
    }
    source = (ROOT / DOCUMENTATION_ROOT / "conf.py").read_text("utf-8")
    exec(compile(source, "conf.py", "exec"), namespace)

    assert namespace["source_suffix"] == {".rst": "restructuredtext"}
    assert "myst_parser" not in namespace["extensions"]  # type: ignore[operator]
    assert "sphinxcontrib.mermaid" not in namespace["extensions"]  # type: ignore[operator]


def test_the_rst_requirements_fixture_builds_under_doc(tmp_path: Path) -> None:
    result = build(tmp_path, fixture_documents(), Path("doc"))

    assert result.returncode == 0, result.stdout + result.stderr
    html = tmp_path / "doc/_build/html/requirements/use-cases/uc-01-enqueue.html"
    page = html.read_text("utf-8")
    assert "Encolar con el disco lleno" in page  # contenido incluido
    assert "Responsabilidad" in (tmp_path / "doc/_build/html/index.html").read_text(
        "utf-8"
    )
    assert "completeness-matrix:start" not in (
        tmp_path / "doc/_build/html/requirements/use-case-model.html"
    ).read_text("utf-8")


def test_a_markdown_file_is_not_a_source(tmp_path: Path) -> None:
    documents = {"index.rst": RST_INDEX, "other.rst": RST_OTHER, "notes.md": "# N\n"}

    result = build(tmp_path, documents, Path("doc"))

    assert result.returncode == 0, result.stdout + result.stderr
    assert not (tmp_path / "doc/_build/html/notes.html").exists()


@pytest.mark.parametrize(
    ("documents", "message"),
    [
        (
            {
                "index.rst": RST_INDEX.replace("<other>", "<nope>"),
                "other.rst": RST_OTHER,
            },
            "undefined label",
        ),
        (
            {
                "index.rst": RST_INDEX,
                "other.rst": RST_OTHER.replace("_other:", "_index:"),
            },
            "duplicate label",
        ),
        (
            {
                "index.rst": RST_INDEX.replace("   other\n", "   other\n   missing\n"),
                "other.rst": RST_OTHER,
            },
            "nonexisting document",
        ),
        (
            {"index.rst": RST_INDEX, "other.rst": RST_OTHER, "orphan.rst": "=\nH\n=\n"},
            "isn't included in any toctree",
        ),
        (
            {
                "index.rst": RST_INDEX + "\n.. include:: missing.inc\n",
                "other.rst": RST_OTHER,
            },
            "missing.inc",
        ),
        (
            {
                "index.rst": RST_INDEX.replace(":term:`job`", ":term:`cola`"),
                "other.rst": RST_OTHER,
            },
            "term not in glossary",
        ),
        (
            {
                "index.rst": RST_INDEX,
                "other.rst": RST_OTHER + "\n.. image:: missing.png\n",
            },
            "missing.png",
        ),
    ],
    ids=["reference", "label", "navigation", "orphan", "include", "term", "resource"],
)
def test_an_rst_defect_fails_the_build(
    tmp_path: Path, documents: dict[str, str], message: str
) -> None:
    result = build(tmp_path, documents, Path("doc"))

    assert result.returncode != 0
    assert message in result.stderr
