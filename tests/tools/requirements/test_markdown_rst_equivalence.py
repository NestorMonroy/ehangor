"""Equivalencia estructural Markdown-RST del modelo de requisitos (1.2.1, §68 a §73).

Los fixtures `fixtures/markdown/` (raíz `doc`) y `fixtures/rst/` (raíz
`doc`, la futura) representan el mismo modelo con las estructuras que los
verificadores interpretan: casos de uso con flujos, estados y criterios, un
candidato, un caso retirado, BR por sección, SUP con estado, decisiones,
riesgos, BReq, procesos, capacidades (con un rango de UC), tablas de diseño,
plan de E3, registro de decisiones, hoja de ruta y las tres vistas generadas.
El fixture RST sigue el estándar de representación RST e incluye un archivo
con `include`, etiquetas, `:ref:`, `:doc:` y un glosario.

La comparación es de representaciones estructuradas (identificadores,
estados, textos sin marcas, relaciones, flujos, criterios, referencias,
procedencia sin sufijo), no de texto ni de HTML.
"""

import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from tools.documentation.layout import DOCUMENTATION_ROOT
from tools.documentation.source_documents import read_document
from tools.requirements import requirements_sources
from tools.requirements.requirements_sources import (
    Sources,
    differences,
    population_summary,
    snapshot,
)

ROOT = Path(__file__).resolve().parents[3]
FIXTURES = Path(__file__).resolve().parent / "fixtures"
MARKDOWN = (FIXTURES / "markdown", Path("doc"))
RST = (FIXTURES / "rst", Path("doc"))
VERIFIER = "tools.requirements.check_requirements_model"
VIEWS = (
    ("requirements/use-case-model", "completeness-matrix"),
    ("requirements/functional-requirements", "functional-requirements"),
    ("requirements/traceability", "traceability-matrix"),
)


def run(module: str, *arguments: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", module, *arguments],
        capture_output=True,
        text=True,
        check=False,
        timeout=120,
        cwd=ROOT,
    )


def verify(
    root: Path, documentation: Path, *extra: str
) -> subprocess.CompletedProcess[str]:
    return run(
        VERIFIER,
        *("--root", str(root), "--documentation-root", documentation.as_posix()),
        *extra,
    )


def copy(fixture: tuple[Path, Path], tmp_path: Path) -> Path:
    target = tmp_path / fixture[0].name
    shutil.copytree(fixture[0], target)
    return target


def population_line(output: str) -> str:
    return next(line for line in output.splitlines() if line.startswith("population:"))


@pytest.mark.parametrize("fixture", [MARKDOWN, RST], ids=["markdown", "rst"])
def test_each_fixture_is_a_coherent_model(fixture: tuple[Path, Path]) -> None:
    result = verify(*fixture)

    assert result.returncode == 0, result.stdout
    assert result.stdout.strip().endswith("requirements model: OK")


def test_both_fixtures_give_the_same_populations() -> None:
    markdown = population_line(verify(*MARKDOWN).stdout)
    rst = population_line(verify(*RST).stdout)

    assert markdown == rst
    assert markdown == (
        "population: 3 UC, 2 specifications, 2 basic flows, 7 alternative and"
        " exception flows, 6 basic steps, 4 FR, 3 criteria, 3 BR, 2 SUP, 2 D, 1 R"
    )


def test_the_markdown_fixture_gives_the_expected_representation() -> None:
    representation = snapshot(Sources(*MARKDOWN))

    first, second = representation["use_cases"]
    assert first["identifier"] == "UC-01"
    assert first["provenance"] == "requirements/use-cases/uc-01-enqueue"
    assert (first["definition"], first["verification"], first["basic_pending"]) == (
        "aceptado",
        "prueba en desarrollo",
        True,
    )
    assert first["steps"] == [
        [1, "El User ejecuta encolar con una URL (ver UC-02)."],
        [2, "El sistema valida la URL y la normaliza."],
        [3, "Durante la extracción, el worker publica el título."],
        [4, "El sistema guarda el job con el estado pendiente."],
    ]
    assert first["flows"] == [
        ["A1", "implementado"],
        ["A2", "ausente"],
        ["A3", "parcial"],
        ["E1", "defecto"],
        ["E2", "sin cualificar"],
        ["E3", "divergente"],
    ]
    assert (first["conditioned"], first["proposed"], first["criteria"]) == (1, 1, 2)
    assert (first["rules"], first["supplementary"], first["needs_windows"]) == (
        2,
        1,
        True,
    )
    assert (second["identifier"], second["definition"]) == ("UC-02", "candidato")
    assert representation["functional_requirements"] == [
        ["FR-01.2", "UC-01", 2, "El sistema valida la URL y la normaliza."],
        ["FR-01.3", "UC-01", 3, "Durante la extracción, el worker publica el título."],
        ["FR-01.4", "UC-01", 4, "El sistema guarda el job con el estado pendiente."],
        ["FR-02.2", "UC-02", 2, "El sistema publica la cola en la carpeta indicada."],
    ]
    assert representation["defined"] == {
        "UC": ["01", "02", "03"],
        "BR": ["01", "02", "04"],
        "SUP": ["F01", "U01"],
        "D": ["1", "2"],
        "R": ["01"],
        "FR": ["01.2", "01.3", "01.4", "02.2"],
    }
    assert representation["rules"] == {
        "1. Reglas vigentes": ["BR-01"],
        "2. Reglas aprobadas sin implementar": ["BR-02"],
        "5. Reglas propuestas": ["BR-04"],
    }
    assert representation["relations"] == {
        "BReq-": {"BReq-1": ["UC-01", "UC-02"]},
        "P": {"P1": ["UC-01", "UC-02"]},
        "C": {"C1": ["UC-01"], "C2": ["UC-02"]},
    }
    assert representation["tables"]["decision-register"] == [
        ["D-1", "Sitios sin extractor", "Requisitos", "Aprobada"],
        ["D-2", "Disco lleno", "Requisitos", "Pendiente"],
    ]
    assert representation["horizons"] == ["H1", "H5"]


def test_the_rst_fixture_gives_an_equivalent_representation() -> None:
    markdown = snapshot(Sources(*MARKDOWN))
    rst = snapshot(Sources(*RST))

    assert differences(markdown, rst) == []


def test_the_comparison_reports_equivalence_with_exit_zero() -> None:
    result = run(
        "tools.requirements.requirements_sources",
        *("--root", str(MARKDOWN[0]), "--documentation-root", "doc"),
        *("--compare-root", str(RST[0]), "--compare-documentation-root", "doc"),
    )

    assert result.returncode == 0, result.stdout
    assert "representation: EQUIVALENT" in result.stdout


@pytest.mark.parametrize(
    ("change", "difference"),
    [
        (("``[estado: defecto]``", "``[estado: parcial]``"), "flows[3][1]: 'defecto'"),
        (("2. El sistema valida", "2. El sistema comprueba"), "steps[1][1]"),
        (("     - UC-01, UC-02", "     - UC-01"), "/relations/P/P1"),
    ],
)
def test_the_comparison_reports_each_structural_difference(
    tmp_path: Path, change: tuple[str, str], difference: str
) -> None:
    rst = copy(RST, tmp_path)
    for path in (rst / "doc").rglob("*.rst"):
        text = path.read_text("utf-8")
        path.write_text(text.replace(*change), "utf-8")

    result = run(
        "tools.requirements.requirements_sources",
        *("--root", str(MARKDOWN[0]), "--documentation-root", "doc"),
        *("--compare-root", str(rst), "--compare-documentation-root", "doc"),
    )

    assert result.returncode == 1, result.stdout
    assert difference in result.stdout


def empty_views(root: Path, documentation: Path) -> None:
    for path in (root / documentation).rglob("*"):
        if path.suffix not in (".md", ".rst"):
            continue
        text = path.read_text("utf-8")
        for _, name in VIEWS:
            text = re.sub(
                rf"(<!-- {name}:start -->|\.\. {name}:start).*?(<!-- {name}:end -->|"
                rf"\.\. {name}:end)",
                r"\1\n\n\2",
                text,
                flags=re.DOTALL,
            )
        path.write_text(text, "utf-8")


def view_cells(root: Path, documentation: Path) -> dict[str, list[list[str]]]:
    sources = Sources(root, documentation)
    cells = {}
    for stem, name in VIEWS:
        path = sources.path(Path(stem))
        assert path is not None
        tables = read_document(path).regions[name]
        cells[name] = [
            [cell.plain for cell in row]
            for table in tables
            for row in table.header + table.rows
        ]
    return cells


@pytest.mark.parametrize("fixture", [MARKDOWN, RST], ids=["markdown", "rst"])
def test_writing_the_views_is_deterministic_and_restores_the_fixture(
    tmp_path: Path, fixture: tuple[Path, Path]
) -> None:
    root = copy(fixture, tmp_path)
    empty_views(root, fixture[1])
    assert verify(root, fixture[1]).returncode == 1

    assert verify(root, fixture[1], "--write").returncode == 0
    first = {p: p.read_text("utf-8") for p in (root / fixture[1]).rglob("*.*")}
    assert verify(root, fixture[1], "--write").returncode == 0
    second = {p: p.read_text("utf-8") for p in (root / fixture[1]).rglob("*.*")}

    assert first == second
    for path, text in first.items():
        original = fixture[0] / path.relative_to(root)
        assert text == original.read_text("utf-8"), path


def test_the_rst_views_are_list_tables_between_comment_markers() -> None:
    text = (RST[0] / "doc/requirements/traceability.rst").read_text("utf-8")

    assert ".. traceability-matrix:start\n\n.. list-table::\n   :header-rows: 1" in text
    assert text.rstrip().endswith(".. traceability-matrix:end")
    assert "<!--" not in text


def test_the_generated_views_have_the_same_cells_in_both_formats() -> None:
    assert view_cells(*MARKDOWN) == view_cells(*RST)


def test_a_view_in_rst_is_generated_from_markdown_sources(tmp_path: Path) -> None:
    root = copy(MARKDOWN, tmp_path)
    catalog = root / "doc/requirements/functional-requirements.md"
    catalog.unlink()
    catalog.with_suffix(".rst").write_text(
        "=======================\nRequisitos funcionales\n=======================\n\n"
        "El catálogo es preliminar; FR-01.2 valida la URL.\n\n"
        ".. functional-requirements:start\n\n.. functional-requirements:end\n",
        "utf-8",
    )

    assert verify(root, MARKDOWN[1], "--write").returncode == 0
    assert verify(root, MARKDOWN[1]).returncode == 0
    generated = view_cells(root, MARKDOWN[1])["functional-requirements"]
    assert generated == view_cells(*MARKDOWN)["functional-requirements"]
    assert "estado **pendiente**" in catalog.with_suffix(".rst").read_text("utf-8")


FLOW_LINE = re.compile(r"^- \*\*[AE]\d+\.", re.MULTILINE)
NUMBERED = re.compile(r"^\d+\. ", re.MULTILINE)


def raw_section(text: str, title: str) -> str:
    """Texto crudo de una sección de primer nivel de un documento RST.

    Lectura independiente del lector: título subrayado con ``-`` (estándar RST,
    R1) hasta el siguiente título de ese nivel.
    """
    heading = rf"\n{re.escape(title)}\n-+\n"
    match = re.search(rf"{heading}(.*?)(?=\n[^\n]+\n-+\n|\Z)", text, re.DOTALL)
    return match.group(1) if match else ""


def test_the_real_documentation_is_read_without_losing_any_item() -> None:
    sources = Sources(ROOT)
    summary = population_summary(sources)
    rows = {row.identifier: row for row in requirements_sources.use_case_rows(sources)}
    specifications = sorted(
        (ROOT / DOCUMENTATION_ROOT / "requirements/use-cases").glob("uc-*.rst")
    )

    assert summary["specifications"] == len(specifications) == len(rows) > 0
    assert sources.use_cases()[1] == []
    for path in specifications:
        text = path.read_text("utf-8")
        row = rows[f"UC-{path.name[3:5]}"]
        flows = sum(
            len(FLOW_LINE.findall(raw_section(text, title)))
            for title in ("Flujos alternativos", "Excepciones")
        )
        assert row.alternatives + row.exceptions == flows, path.name
        assert len(row.steps) == len(
            NUMBERED.findall(raw_section(text, "Flujo básico"))
        )
        assert row.criteria == len(
            NUMBERED.findall(raw_section(text, "Criterios de aceptación"))
        )
    assert all(summary[name] > 0 for name in requirements_sources.EXPECTED_POPULATIONS)
