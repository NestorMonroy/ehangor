"""Lectores de Markdown y RST: la misma estructura en los dos formatos (§64 a §67)."""

from pathlib import Path

import pytest
from docutils.parsers.rst import directives, roles

from tools.documentation.document_structure import (
    LITERAL,
    REFERENCE,
    STRONG,
    TEXT,
    DocumentStructure,
    InterpretationError,
    markdown_inline,
    render_markdown,
    render_rst,
)
from tools.documentation.markdown_reader import read_markdown
from tools.documentation.rst_reader import read_rst
from tools.documentation.source_documents import (
    UnresolvedSourceError,
    read_document,
    resolve,
)

MARKDOWN = """# UC-01: Encolar

- **Estado:** aceptado. Implementación: parcial.
- **Verificación:** pruebas automáticas.

## Flujo básico

1. El User ejecuta `encolar` ([UC-02](uc-02.md)).
2. El sistema valida la URL.
   - detalle anidado
3. El worker publica el título.

## Flujos alternativos

- **A1. Repetida** `[estado: implementado]`: informa.

```text
| BR-99 | dentro de un bloque de código |
```

<!-- x-table:start -->
| UC | Estado |
|---|---|
| UC-01 | **Windows** \\| CLI |
<!-- x-table:end -->
"""

RST = """.. _uc-01:

==============
UC-01: Encolar
==============

:Estado: aceptado. Implementación: parcial.
:Verificación: pruebas automáticas.

Flujo básico
------------

1. El User ejecuta ``encolar`` (:ref:`UC-02 <uc-02>`).
2. El sistema valida la URL.

   - detalle anidado

3. El worker publica el título.

Flujos alternativos
-------------------

- **A1. Repetida** ``[estado: implementado]``: informa.

.. code-block:: text

   | BR-99 | dentro de un bloque de código |

.. x-table:start

.. list-table::
   :header-rows: 1

   * - UC
     - Estado
   * - UC-01
     - **Windows** | CLI

.. x-table:end
"""


def structure(document_format: str) -> DocumentStructure:
    if document_format == "markdown":
        return read_markdown(MARKDOWN, Path("uc-01.md"))
    return read_rst(RST, Path("uc-01.rst"))


@pytest.mark.parametrize("document_format", ["markdown", "rst"])
def test_both_readers_give_the_same_structure(document_format: str) -> None:
    document = structure(document_format)

    assert document.title is not None and document.title.plain == "UC-01: Encolar"
    assert {name: value.plain for name, value in document.fields.items()} == {
        "Estado": "aceptado. Implementación: parcial.",
        "Verificación": "pruebas automáticas.",
    }
    steps = document.section_lists("Flujo básico", ordered=True)
    assert [(item.number, item.content.plain) for item in steps] == [
        (1, "El User ejecuta encolar (UC-02)."),
        (2, "El sistema valida la URL."),
        (3, "El worker publica el título."),
    ]
    (flow,) = document.section_lists("Flujos alternativos", ordered=False)
    assert [s.kind for s in flow.content.leading()][:2] == [STRONG, LITERAL]
    assert document.regions["x-table"][0].cells() == [["UC-01", "Windows | CLI"]]
    assert "Windows" in document.strong
    assert all(
        "BR-99" not in cell
        for table in document.tables
        for row in table.cells()
        for cell in row
    )


def test_the_rst_reader_keeps_labels_references_and_terms() -> None:
    glossary = "\n.. glossary::\n\n   job\n      Una descarga.\n"
    text = RST + glossary + "\nVer :term:`job` y :doc:`/index`.\n"

    document = read_rst(text, Path("uc-01.rst"))

    assert document.labels == ["uc-01"]
    assert document.terms == {"job"}
    assert {(r.kind, r.target) for r in document.references} >= {
        ("ref", "uc-02"),
        ("term", "job"),
        ("doc", "/index"),
    }


def test_the_rst_reader_resolves_inclusions(tmp_path: Path) -> None:
    (tmp_path / "table.inc").write_text(
        ".. list-table::\n   :header-rows: 1\n\n   * - BR\n   * - BR-01\n", "utf-8"
    )
    path = tmp_path / "rules.rst"
    path.write_text("======\nReglas\n======\n\n.. include:: table.inc\n", "utf-8")

    document = read_document(path)

    assert document.tables[0].cells() == [["BR-01"]]


@pytest.mark.parametrize(
    "text",
    [
        "=====\nTítulo largo\n=====\n",
        "======\nTítulo\n======\n\n.. unknown:: x\n",
        "======\nTítulo\n======\n\nVer :unknown:`x`.\n",
        "======\nTítulo\n======\n\n.. list-table::\n\n   * - a\n     - b\n   * - c\n",
    ],
    ids=["short-underline", "unknown-directive", "unknown-role", "invalid-list-table"],
)
def test_the_rst_reader_refuses_what_it_cannot_interpret(text: str) -> None:
    with pytest.raises(InterpretationError):
        read_rst(text, Path("bad.rst"))


def test_reading_restores_the_docutils_registry() -> None:
    def registry() -> tuple[dict[str, object], dict[str, object]]:
        return dict(vars(directives)["_directives"]), dict(vars(roles)["_roles"])

    before = registry()

    read_rst(RST, Path("uc-01.rst"))

    assert registry() == before


def test_a_failed_parse_also_restores_the_docutils_registry(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    from tools.documentation import rst_reader

    before = dict(vars(directives)["_directives"]), dict(vars(roles)["_roles"])

    def failing_parse(*_args: object, **_kwargs: object) -> None:
        assert vars(directives)["_directives"] != before[0]  # sustitutos activos
        raise RuntimeError("parser stopped")

    monkeypatch.setattr(rst_reader, "publish_doctree", failing_parse)

    with pytest.raises(InterpretationError):
        read_rst("======\nTítulo\n======\n", Path("bad.rst"))

    assert (
        dict(vars(directives)["_directives"]),
        dict(vars(roles)["_roles"]),
    ) == before


def test_a_repeated_markdown_marker_is_an_interpretation_error() -> None:
    text = "# T\n\n<!-- a:start -->\n<!-- a:start -->\n<!-- a:end -->\n"

    with pytest.raises(InterpretationError):
        read_markdown(text, Path("t.md"))


def test_an_unpaired_marker_opens_no_region() -> None:
    document = read_markdown("# T\n\n<!-- a:start -->\n| x |\n", Path("t.md"))

    assert "a" not in document.regions


def test_markdown_inline_segments_and_conversions() -> None:
    inline = markdown_inline("El `job` **activo** ([UC-02](uc-02.md)) a \\| b")

    assert [s.kind for s in inline.segments] == [
        TEXT,
        LITERAL,
        TEXT,
        STRONG,
        TEXT,
        REFERENCE,
        TEXT,
    ]
    assert inline.plain == "El job activo (UC-02) a | b"
    assert render_markdown(inline) == "El `job` **activo** (UC-02) a \\| b"
    assert render_rst(inline) == "El ``job`` **activo** (UC-02) a \\| b"


def test_an_rst_inline_converts_to_markdown() -> None:
    document = read_rst(RST, Path("uc-01.rst"))
    step = document.section_lists("Flujo básico", ordered=True)[0].content

    assert render_rst(step) == "El User ejecuta ``encolar`` (UC-02)."
    assert render_markdown(step) == "El User ejecuta `encolar` (UC-02)."


def test_resolution_refuses_two_formats_and_unknown_suffixes(tmp_path: Path) -> None:
    (tmp_path / "a.md").write_text("# A\n", "utf-8")
    assert resolve(tmp_path, Path("a")) == tmp_path / "a.md"
    (tmp_path / "a.rst").write_text("=\nA\n=\n", "utf-8")
    with pytest.raises(UnresolvedSourceError, match="more than one format"):
        resolve(tmp_path, Path("a"))
    (tmp_path / "b.adoc").write_text("= B\n", "utf-8")
    with pytest.raises(UnresolvedSourceError, match="unrecognized format"):
        resolve(tmp_path, Path("b"))
    assert resolve(tmp_path, Path("c")) is None


def test_the_markdown_reader_does_not_read_myst_labels() -> None:
    document = read_markdown("# T\n\n(t-a)=\n\n## A\n", Path("t.md"))

    assert document.labels == []
    assert document.anchors == {"t", "a"}


def test_both_readers_take_the_first_paragraph_of_a_field() -> None:
    markdown = read_markdown(
        "# T\n\n- **Plan:** primero.\n\n  Segundo.\n- **Plan:** otro.\n", Path("t.md")
    )
    rst = read_rst(
        "=\nT\n=\n\n:Plan: primero.\n\n   Segundo.\n:Plan: otro.\n", Path("t.rst")
    )

    assert markdown.fields["Plan"].plain == rst.fields["Plan"].plain == "primero."


def test_markdown_inline_follows_commonmark_escapes_and_code_spans() -> None:
    inline = markdown_inline("A\\<n> y ` x ` y `git diff a `b")

    assert inline.plain == "A<n> y x y git diff a b"
    assert [s.text for s in inline.segments if s.kind == "literal"] == [
        "x",
        "git diff a ",
    ]


def test_an_escaped_bar_in_a_markdown_cell_is_a_bar_also_in_code() -> None:
    document = read_markdown("| A |\n|---|\n| `a \\| b` |\n", Path("t.md"))

    assert document.tables[0].cells() == [["a | b"]]
