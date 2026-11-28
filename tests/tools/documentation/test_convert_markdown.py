"""Conversión Markdown (MyST) → RST (convert_markdown.py; 1.3.0, §83 a §87).

Cada prueba convierte una raíz mínima en una carpeta temporal y comprueba la
forma del estándar RST, la lectura con el lector RST, las referencias, los
rechazos (código 2 sin escribir nada), el determinismo, la idempotencia y la
conversión por lotes (raíz mixta).
"""

import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from tools.documentation.convert_markdown import slug, slug_label
from tools.documentation.rst_reader import read_rst
from tools.requirements.requirements_sources import Sources, differences, snapshot

MODULE = "tools.documentation.convert_markdown"
FIXTURES = Path(__file__).resolve().parents[1] / "requirements/fixtures"


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def convert(root: Path, *arguments: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", MODULE, "--root", str(root), *arguments],
        capture_output=True,
        text=True,
        check=False,
        timeout=120,
    )


INDEX = """# Inicio

- **Responsabilidad:** índice de prueba.
- **Estado:** revisado.

Ver [la sección](guide.md#2-detalles-del-paso), [la guía](guide.md),
[los datos](data.json), [Sphinx](https://www.sphinx-doc.org) y
[aquí](#otra-parte).

```{toctree}
:maxdepth: 1

guide
```

## Otra parte

1. Primer paso con `código ` y **negrita**s.
2. Segundo paso.

| Id | Texto |
|---|---|
| A-1 | Uno \\| dos |
| A-2 | - |

<!-- view:start -->
| Id | Valor |
|---|---|
| X | `y` |
<!-- view:end -->

```mermaid
---
config:
  theme: base
---
flowchart LR
    A --> B
```

```python
print("hola")
```

> Una cita.

:::{note}
Nota con *cursiva*.
:::
"""
GUIDE = """# Guía

- **Estado:** propuesto.

## 1. Pasos

Texto con ``doble ``` comillas``.

## 2. Detalles del paso

Detalle.
"""


@pytest.fixture
def root(tmp_path: Path) -> Path:
    write(tmp_path / "README.md", "# R\n\n[Inicio](doc/index.md)\n")
    write(tmp_path / "doc/index.md", INDEX)
    write(tmp_path / "doc/guide.md", GUIDE)
    write(tmp_path / "doc/data.json", "{}\n")
    return tmp_path


def test_a_root_is_converted_to_the_rst_standard(root: Path) -> None:
    result = convert(root)

    assert result.returncode == 0, result.stdout
    assert "conversion: 2 converted, 1 adapted" in result.stdout
    index = (root / "doc/index.rst").read_text("utf-8")
    assert not (root / "doc/index.md").exists()
    assert index.startswith(".. _index:\n\n======\nInicio\n======\n\n")
    assert ":Responsabilidad: índice de prueba.\n:Estado: revisado." in index
    assert ":ref:`la sección <guide-2-detalles-del-paso>`" in index
    assert ":doc:`la guía </guide>`" in index
    assert ":download:`los datos <data.json>`" in index
    assert "`Sphinx <https://www.sphinx-doc.org>`__" in index
    assert ":ref:`aquí <index-otra-parte>`" in index
    assert ".. toctree::\n   :maxdepth: 1\n\n   guide" in index
    assert ".. _index-otra-parte:\n\nOtra parte\n----------" in index
    assert "1. Primer paso con ``código``  y **negrita**\\ s." in index
    assert ".. list-table::\n   :header-rows: 1\n   :widths: auto" in index
    assert "     - Uno \\| dos" in index
    assert "     - \\-" in index
    assert ".. view:start\n\n.. list-table::" in index
    assert ".. mermaid::\n\n   ---\n   config:" in index
    assert '.. code-block:: python\n\n   print("hola")' in index
    assert "   Una cita." in index
    assert ".. note::\n\n   Nota con *cursiva*." in index
    guide = (root / "doc/guide.rst").read_text("utf-8")
    assert ".. _guide-2-detalles-del-paso:\n\n2. Detalles del paso\n" in guide
    assert ":literal:`doble \\`\\`\\` comillas`" in guide
    assert "(doc/index.rst)" in (root / "README.md").read_text("utf-8")


def test_the_converted_documents_are_read_by_the_rst_reader(root: Path) -> None:
    assert convert(root).returncode == 0
    path = root / "doc/index.rst"
    document = read_rst(path.read_text("utf-8"), path)

    assert document.title is not None and document.title.plain == "Inicio"
    assert document.fields["Estado"].plain == "revisado."
    steps = document.section_lists("Otra parte", ordered=True)
    assert [(i.number, i.content.plain) for i in steps] == [
        (1, "Primer paso con código y negritas."),
        (2, "Segundo paso."),
    ]
    assert document.tables[0].cells() == [["A-1", "Uno | dos"], ["A-2", "-"]]
    assert document.regions["view"][0].cells() == [["X", "y"]]
    assert {r.kind for r in document.references} == {
        "ref",
        "doc",
        "download",
        "external",
    }
    assert {"index", "index-otra-parte"} <= set(document.labels)


def test_the_conversion_is_deterministic_and_idempotent(
    root: Path, tmp_path: Path
) -> None:
    other = tmp_path / "other"
    shutil.copytree(root / "doc", other / "doc")
    shutil.copy(root / "README.md", other / "README.md")
    assert convert(root).returncode == 0
    assert convert(other).returncode == 0
    first = {p.name: p.read_bytes() for p in (root / "doc").glob("*.*")}
    second = {p.name: p.read_bytes() for p in (other / "doc").glob("*.*")}
    assert first == second

    again = convert(root)

    assert again.returncode == 0
    assert "conversion: 0 converted, 0 adapted" in again.stdout
    assert {p.name: p.read_bytes() for p in (root / "doc").glob("*.*")} == first


def test_a_dry_run_writes_nothing(root: Path) -> None:
    result = convert(root, "--dry-run")

    assert result.returncode == 0
    assert "(dry run)" in result.stdout
    assert (root / "doc/index.md").exists()
    assert not (root / "doc/index.rst").exists()


@pytest.mark.parametrize(
    ("change", "message"),
    [
        (("| A-2 | - |", "| A-2 | - | sobra |"), "more cells than its header"),
        (("| A-2 | - |", "| A-2 | - |\nTexto pegado"), "text right after a table"),
        (("> Una cita.", "| sin | separador |"), "without a separator row"),
        (("Segundo paso.", "Segundo <b>paso</b>."), "unsupported inline html_inline"),
        (("Segundo paso.", "Segundo ![x](data.json)."), "unsupported inline image"),
        (("guide.md#2-detalles", "guide.md#3-detalles"), "missing anchor"),
        (("(data.json)", "(nada.json)"), "missing destination"),
        (("> Una cita.", "<div>x</div>"), "HTML block"),
    ],
)
def test_a_document_that_cannot_be_converted_is_refused_without_writing(
    root: Path, change: tuple[str, str], message: str
) -> None:
    index = root / "doc/index.md"
    index.write_text(index.read_text("utf-8").replace(*change), "utf-8")

    result = convert(root)

    assert result.returncode == 2, result.stdout
    assert message in result.stdout
    assert "conversion: REFUSED (nothing written)" in result.stdout
    assert not list((root / "doc").glob("*.rst"))
    assert index.exists()


def test_a_label_scheme_that_repeats_labels_is_refused(root: Path) -> None:
    write(root / "schemes/constant.py", "def label(docname, anchor):\n    return 'x'\n")

    result = subprocess.run(
        [
            *(sys.executable, "-m", MODULE, "--root", str(root)),
            *("--label-scheme", "constant:label"),
        ],
        capture_output=True,
        text=True,
        check=False,
        timeout=120,
        env={"PYTHONPATH": f"{root / 'schemes'}:{Path.cwd()}"},
    )

    assert result.returncode == 2, result.stdout + result.stderr
    assert "label x for" in result.stdout


def test_third_party_material_is_not_converted(root: Path) -> None:
    write(root / "doc/knowledge-base/references/book.md", "# Libro\n")
    write(root / "doc/knowledge-base/references/index.md", "# Referencias\n")

    refused = convert(root, "--paths", "knowledge-base/references/book.md")
    converted = convert(root)

    assert refused.returncode == 2
    assert "third-party material is not converted" in refused.stdout
    assert converted.returncode == 0
    references = root / "doc/knowledge-base/references"
    assert (references / "book.md").exists()
    assert (references / "index.rst").exists()


def test_a_batch_leaves_a_mixed_root_with_resolvable_links(root: Path) -> None:
    result = convert(root, "--paths", "guide.md")

    assert result.returncode == 0, result.stdout
    index = (root / "doc/index.md").read_text("utf-8")
    assert "[la sección](#guide-2-detalles-del-paso)" in index
    assert "[la guía](guide.rst)" in index
    links = subprocess.run(
        [sys.executable, "-m", "tools.documentation.check_links", "--root", str(root)],
        capture_output=True,
        text=True,
        check=False,
        timeout=120,
    )
    assert links.returncode == 0, links.stdout


def test_a_markdown_heading_cited_from_a_converted_document_gets_a_label(
    root: Path,
) -> None:
    guide = root / "doc/guide.md"
    guide.write_text(
        guide.read_text("utf-8") + "\n[Volver](index.md#otra-parte)\n", "utf-8"
    )

    assert convert(root, "--paths", "guide.md").returncode == 0

    index = (root / "doc/index.md").read_text("utf-8")
    assert "(index-otra-parte)=\n\n## Otra parte" in index
    guide_rst = (root / "doc/guide.rst").read_text("utf-8")
    assert ":ref:`Volver <index-otra-parte>`" in guide_rst
    assert convert(root).returncode == 0
    final = (root / "doc/index.rst").read_text("utf-8")
    assert final.count(".. _index-otra-parte:") == 1


def test_the_label_scheme_gives_ascii_kebab_case() -> None:
    assert slug("1. Productos metodológicos ¿") == "1-productos-metodologicos"
    assert slug_label("a/b_c", "1-año") == "a-b-c-1-ano"
    assert slug_label("index", None) == "index"


def test_the_markdown_requirements_fixture_converts_to_an_equivalent_model(
    tmp_path: Path,
) -> None:
    root = tmp_path / "markdown"
    shutil.copytree(FIXTURES / "markdown", root)
    before = snapshot(Sources(FIXTURES / "markdown"))

    result = convert(root)

    assert result.returncode == 0, result.stdout
    assert not list((root / "doc").rglob("*.md"))
    assert differences(before, snapshot(Sources(root))) == []
    verifier = subprocess.run(
        [
            *(sys.executable, "-m", "tools.requirements.check_requirements_model"),
            *("--root", str(root)),
        ],
        capture_output=True,
        text=True,
        check=False,
        timeout=120,
    )
    assert verifier.returncode == 0, verifier.stdout


def test_inline_code_inside_bold_keeps_its_dashes_on_the_site(tmp_path: Path) -> None:
    write(tmp_path / "README.md", "# R\n")
    write(
        tmp_path / "doc/index.md",
        "# Inicio\n\n- **A5. `--keep-waiting`** ``[estado: implementado]``: texto.\n",
    )

    result = convert(tmp_path)

    assert result.returncode == 0, result.stdout
    text = (tmp_path / "doc/index.rst").read_text("utf-8")
    assert "**A5. -\\-keep-waiting**" in text
    document = read_rst(text, Path("index.rst"))
    assert "A5. --keep-waiting" in document.strong
