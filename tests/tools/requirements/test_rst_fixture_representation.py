"""Representación del modelo de requisitos en el fixture RST (1.2.1, §68 a §73).

El fixture `fixtures/rst/` (raíz `doc`) representa un modelo con las
estructuras que los verificadores interpretan: casos de uso con flujos,
estados y criterios, un candidato, un caso retirado, BR por sección, SUP con
estado, decisiones, riesgos, BReq, procesos, capacidades (con un rango de
UC), tablas de diseño, plan de E3, registro de decisiones, hoja de ruta y
las tres vistas generadas.
El fixture RST sigue el estándar de representación RST e incluye un archivo
con `include`, etiquetas, `:ref:`, `:doc:` y un glosario.

Hasta la 1.4.0 este módulo comparaba el fixture con su equivalente Markdown;
la lectura de Markdown se retiró (§130) y las expectativas sobre la
representación, las poblaciones y las vistas se comprueban sobre el fixture
RST, con los mismos valores. La comparación de dos raíces
(`requirements_sources --compare-root`) sigue vigente y se prueba entre dos
copias RST.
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


def test_the_fixture_is_a_coherent_model() -> None:
    result = verify(*RST)

    assert result.returncode == 0, result.stdout
    assert result.stdout.strip().endswith("requirements model: OK")


def test_the_fixture_gives_the_expected_populations() -> None:
    assert population_line(verify(*RST).stdout) == (
        "population: 3 UC, 2 specifications, 2 basic flows, 7 alternative and"
        " exception flows, 6 basic steps, 4 FR, 3 criteria, 3 BR, 2 SUP, 2 D, 1 R"
    )


def test_the_fixture_gives_the_expected_representation() -> None:
    representation = snapshot(Sources(*RST))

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


def test_a_copy_of_the_fixture_has_no_differences(tmp_path: Path) -> None:
    copied = copy(RST, tmp_path)

    assert differences(snapshot(Sources(*RST)), snapshot(Sources(copied, RST[1]))) == []


def test_the_comparison_reports_equivalence_with_exit_zero() -> None:
    result = run(
        "tools.requirements.requirements_sources",
        *("--root", str(RST[0]), "--documentation-root", "doc"),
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
        *("--root", str(RST[0]), "--documentation-root", "doc"),
        *("--compare-root", str(rst), "--compare-documentation-root", "doc"),
    )

    assert result.returncode == 1, result.stdout
    assert difference in result.stdout


def empty_views(root: Path, documentation: Path) -> None:
    for path in (root / documentation).rglob("*"):
        if path.suffix != ".rst":
            continue
        text = path.read_text("utf-8")
        for _, name in VIEWS:
            text = re.sub(
                rf"(\.\. {name}:start).*?(\.\. {name}:end)",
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


def test_writing_the_views_is_deterministic_and_restores_the_fixture(
    tmp_path: Path,
) -> None:
    fixture = RST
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


def test_the_generated_views_have_the_expected_first_rows() -> None:
    cells = view_cells(*RST)

    assert cells["completeness-matrix"][1] == [
        *("UC-01", "aceptado", "3", "3", "1", "1", "1", "1", "1", "1", "1", "1"),
        *("2", "1", "2", "prueba en desarrollo", "Sí"),
    ]
    assert cells["functional-requirements"][1] == [
        *("FR-01.2", "UC-01 paso 2", "El sistema valida la URL y la normaliza."),
        *("aceptado", "pendiente"),
    ]
    assert cells["traceability-matrix"][1] == [
        *("UC-01", "aceptado", "BReq-1", "P1", "C1", "3", "3", "3", "2"),
        *("pendiente", "prueba en desarrollo"),
    ]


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
