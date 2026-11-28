"""Reglas de validez de un SVG de PlantUML frente a su fuente, sin Java (DN-08).

Accesorios versionados en `fixtures/`:

- `valid/job-queue.puml` y `valid/job-queue.svg`: el SVG lo generó
  `render_diagrams.py` con el JAR fijado (PlantUML 1.2026.10) y Graphviz 2.43.0.
- `error-images/graphviz-crash.svg`: salida real de PlantUML 1.2026.10 para
  `valid/job-queue.puml` con un `dot` que falla al dibujar (código 200). Lleva
  la versión fijada y la fuente incrustada correcta: solo la marca de error lo
  delata.
- `error-images/cannot-find-graphviz-1.2022.12.svg`: salida real de PlantUML
  1.2022.12 (copia no cualificada del experimento de la 1.2.1) sin Graphviz,
  que terminó con **código 0**.
"""

from pathlib import Path

import pytest

from tools.documentation.diagrams.plantuml import (
    ERROR_MARKERS,
    NO_GRAPHVIZ,
    PLANTUML,
    add_stamp,
    comparable_text,
    decode_plantuml_text,
    diagram_problems,
    inspect_svg,
    plantuml_svgs_without_source,
    read_source,
    stamp_text,
    svg_problems,
)

FIXTURES = Path(__file__).parent / "fixtures"
SOURCE = FIXTURES / "valid" / "job-queue.puml"
SVG = FIXTURES / "valid" / "job-queue.svg"
CRASH = FIXTURES / "error-images" / "graphviz-crash.svg"
OLD_NO_GRAPHVIZ = FIXTURES / "error-images" / "cannot-find-graphviz-1.2022.12.svg"


def stamped(svg: bytes, graphviz: str = "2.43.0", source: Path = SOURCE) -> bytes:
    sha = read_source(source).sha256
    return add_stamp(svg, stamp_text(sha, PLANTUML.sha256, graphviz))


def without_stamp(svg: bytes) -> bytes:
    start = svg.index(b"<?ehangor-diagram")
    end = svg.index(b"?>", start) + 2
    return svg[:start] + svg[end:]


def test_versioned_fixture_is_valid_and_up_to_date() -> None:
    assert diagram_problems(SOURCE) == []


def test_embedded_source_decodes_to_the_body_of_the_puml() -> None:
    facts = inspect_svg(SVG.read_bytes())
    embedded = decode_plantuml_text(facts.embedded_sources[0])
    assert comparable_text(embedded) == comparable_text(read_source(SOURCE).body)
    assert "-- con comentario" in embedded


def test_svg_carries_the_pinned_version_and_one_stamp() -> None:
    facts = inspect_svg(SVG.read_bytes())
    assert facts.plantuml_versions == (PLANTUML.version,)
    assert facts.stamp is not None
    assert facts.stamp["graphviz"] != NO_GRAPHVIZ


def test_graphviz_crash_image_is_rejected_although_source_and_version_match() -> None:
    crash = CRASH.read_bytes()
    facts = inspect_svg(crash)
    embedded = decode_plantuml_text(facts.embedded_sources[0])
    assert comparable_text(embedded) == comparable_text(read_source(SOURCE).body)
    assert facts.plantuml_versions == (PLANTUML.version,)
    problems = svg_problems(read_source(SOURCE), stamped(crash))
    assert problems
    assert all("error image" in problem for problem in problems)


def test_error_image_written_with_exit_code_zero_is_rejected() -> None:
    problems = svg_problems(read_source(SOURCE), OLD_NO_GRAPHVIZ.read_bytes())
    assert any("Cannot find Graphviz" in problem for problem in problems)
    assert any("version" in problem for problem in problems)


def test_the_heuristic_of_the_origin_does_not_see_the_crash_image() -> None:
    # Defecto previo (kaupamex-docs 8fa9ef9, prerender_plantuml.py:241-243):
    # solo los primeros 300 caracteres y la palabra «Error».
    first = CRASH.read_text("utf-8")[:300]
    assert not ("Error" in first and "@startuml" not in first)
    assert inspect_svg(CRASH.read_bytes()).error_markers


@pytest.mark.parametrize("marker", ERROR_MARKERS)
def test_every_error_marker_in_a_text_is_detected(marker: str) -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg"><text>{marker}</text></svg>'
    assert inspect_svg(svg.encode()).error_markers == (marker,)


def test_error_marker_inside_a_comment_is_not_an_error_image() -> None:
    svg = b'<svg xmlns="http://www.w3.org/2000/svg"><!--Syntax Error?--></svg>'
    assert inspect_svg(svg).error_markers == ()


def test_error_text_after_a_comment_is_detected() -> None:
    svg = b'<svg xmlns="http://www.w3.org/2000/svg"><!--x-->Syntax Error?</svg>'
    assert inspect_svg(svg).error_markers == ("Syntax Error?",)


def test_changed_source_makes_the_svg_stale(tmp_path: Path) -> None:
    source = tmp_path / "job-queue.puml"
    source.write_text(SOURCE.read_text("utf-8").replace("Job :", "Job : holds"))
    (tmp_path / "job-queue.svg").write_bytes(SVG.read_bytes())
    problems = diagram_problems(source)
    assert any("differs from the .puml" in problem for problem in problems)
    assert any("source-sha256" in problem for problem in problems)


def test_byte_change_outside_the_body_is_caught_by_the_stamp(tmp_path: Path) -> None:
    source = tmp_path / "job-queue.puml"
    source.write_bytes(SOURCE.read_bytes() + b"\n")
    (tmp_path / "job-queue.svg").write_bytes(SVG.read_bytes())
    problems = diagram_problems(source)
    assert len(problems) == 1
    assert "source-sha256" in problems[0]


def test_source_checked_out_with_crlf_is_still_up_to_date(tmp_path: Path) -> None:
    source = tmp_path / "job-queue.puml"
    source.write_bytes(SOURCE.read_bytes().replace(b"\n", b"\r\n"))
    (tmp_path / "job-queue.svg").write_bytes(SVG.read_bytes())
    assert diagram_problems(source) == []


def test_missing_svg_is_reported(tmp_path: Path) -> None:
    source = tmp_path / "job-queue.puml"
    source.write_bytes(SOURCE.read_bytes())
    assert diagram_problems(source) == ["job-queue.svg is missing"]


@pytest.mark.parametrize(
    "content",
    [b"", b"not xml", b"<svg", b"<html><body/></html>", b"<svg>no namespace</svg>"],
)
def test_something_that_is_not_an_svg_is_rejected(content: bytes) -> None:
    problems = svg_problems(read_source(SOURCE), content)
    assert problems
    assert "not an SVG document" in problems[0]


def test_svg_without_stamp_is_rejected() -> None:
    problems = svg_problems(read_source(SOURCE), without_stamp(SVG.read_bytes()))
    assert problems == ["the SVG has no single <?ehangor-diagram?> stamp"]


def test_svg_with_two_stamps_is_rejected() -> None:
    problems = svg_problems(read_source(SOURCE), stamped(SVG.read_bytes()))
    assert problems == ["the SVG has no single <?ehangor-diagram?> stamp"]


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("jar-sha256", "0" * 64),
        ("plantuml", "1.2022.12"),
        ("format", "0"),
        ("source-sha256", "f" * 64),
    ],
)
def test_stamp_that_differs_from_the_pinned_configuration_is_rejected(
    field: str, value: str
) -> None:
    svg = SVG.read_text("utf-8")
    facts = inspect_svg(svg.encode())
    assert facts.stamp is not None
    changed = svg.replace(f'{field}="{facts.stamp[field]}"', f'{field}="{value}"')
    problems = svg_problems(read_source(SOURCE), changed.encode())
    assert problems == [f"stamp {field} is {value!r}, expected {facts.stamp[field]!r}"]


def test_svg_of_another_plantuml_version_is_rejected() -> None:
    svg = SVG.read_text("utf-8").replace(
        f"<?plantuml {PLANTUML.version}?>", "<?plantuml 1.2025.0?>"
    )
    problems = svg_problems(read_source(SOURCE), svg.encode())
    assert problems == [f"PlantUML version ('1.2025.0',), expected {PLANTUML.version}"]


def test_layout_without_graphviz_needs_the_smetana_pragma(tmp_path: Path) -> None:
    unstamped = without_stamp(SVG.read_bytes())
    problems = svg_problems(read_source(SOURCE), stamped(unstamped, NO_GRAPHVIZ))
    assert len(problems) == 1
    assert "without Graphviz" in problems[0]
    smetana = tmp_path / "smetana.puml"
    smetana.write_text(
        SOURCE.read_text("utf-8").replace(
            "@startuml\n", "@startuml\n!pragma layout smetana\n"
        )
    )
    assert read_source(smetana).smetana


def test_svg_without_embedded_source_is_rejected() -> None:
    svg = SVG.read_text("utf-8")
    start = svg.index("<?plantuml-src")
    end = svg.index("?>", start) + 2
    problems = svg_problems(read_source(SOURCE), (svg[:start] + svg[end:]).encode())
    assert problems == [
        "the SVG has no single embedded PlantUML source (<?plantuml-src?>)"
    ]


@pytest.mark.parametrize(
    ("text", "problem"),
    [
        ("class A\n", "exactly one @startuml"),
        ("@startuml\nclass A\n@enduml\n@startuml\nclass B\n@enduml\n", "exactly one"),
        ("@startuml named\nclass A\n@enduml\n", "must not name"),
        ("@startuml\n!include styles.puml\nclass A\n@enduml\n", "!include"),
        ("@enduml\n@startuml\n", "exactly one"),
    ],
)
def test_source_structure_outside_the_contract_is_reported(
    tmp_path: Path, text: str, problem: str
) -> None:
    source = tmp_path / "diagram.puml"
    source.write_text(text)
    assert any(problem in found for found in read_source(source).structure_problems)


def test_source_that_is_not_utf8_is_reported(tmp_path: Path) -> None:
    source = tmp_path / "diagram.puml"
    source.write_bytes(b"@startuml\nclass \xff\n@enduml\n")
    assert diagram_problems(source)[0].startswith("the source cannot be read")


def test_text_that_is_not_plantuml_encoding_is_refused() -> None:
    with pytest.raises(ValueError, match="not PlantUML text encoding"):
        decode_plantuml_text("not*valid")
    with pytest.raises(ValueError, match="not PlantUML text encoding"):
        decode_plantuml_text("AAAA")


def test_comparison_ignores_line_endings_and_blank_edges_only() -> None:
    assert comparable_text("\n\nclass A  \r\nclass B\n\n") == "class A  \nclass B"
    assert comparable_text("class A") != comparable_text("class  A")


def test_plantuml_svg_without_source_is_an_orphan(tmp_path: Path) -> None:
    (tmp_path / "left.svg").write_bytes(SVG.read_bytes())
    (tmp_path / "logo.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg"/>')
    (tmp_path / "kept.svg").write_bytes(SVG.read_bytes())
    (tmp_path / "kept.puml").write_bytes(SOURCE.read_bytes())
    orphans = plantuml_svgs_without_source(sorted(tmp_path.glob("*.svg")))
    assert orphans == [tmp_path / "left.svg"]


def test_stamp_needs_a_closing_svg_tag() -> None:
    with pytest.raises(ValueError, match="closing"):
        add_stamp(b"<svg>", "<?x?>")


def test_inspection_is_deterministic() -> None:
    assert inspect_svg(SVG.read_bytes()) == inspect_svg(SVG.read_bytes())
