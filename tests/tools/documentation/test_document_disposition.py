import csv
import subprocess
import sys
from pathlib import Path

import pytest

MODULE = "tools.documentation.document_disposition"
HEADER = [
    "path",
    "responsibility",
    "authority",
    "state",
    "disposition",
    "target",
    "conversion",
    "justification",
    "risks",
    "tests",
]
DOCUMENTS = {
    "doc/conf.py": "",
    "doc/index.rst": "======\nInicio\n======\n\nVer :doc:`area/guide`.\n",
    "doc/area/guide.rst": "====\nGuía\n====\n\nVolver a :doc:`/index`.\n",
    "README.md": "# Proyecto\n\n[Guía](doc/area/guide.rst)\n",
    "scripts/tool.py": 'GUIDE = "doc/area/guide.rst"\n',
}
DOCUMENT_ROWS = ("conf.py", "index.rst", "area/guide.rst")


def rows_of(*changed: dict[str, str]) -> list[dict[str, str]]:
    """Una fila por documento; las dadas sustituyen a la de su ruta."""
    replaced = {r["path"]: r for r in changed}
    return [replaced.get(path) or row(path) for path in DOCUMENT_ROWS]


@pytest.fixture
def repository(tmp_path: Path) -> Path:
    root = tmp_path / "repository"
    for name, text in DOCUMENTS.items():
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text(text, "utf-8")
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    subprocess.run(["git", "-C", str(root), "add", "."], check=True)
    return root


def write_data(path: Path, rows: list[dict[str, str]]) -> Path:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows)
    return path


def row(
    path: str,
    disposition: str = "MOVE",
    target: str | None = None,
    conversion: str = "NONE",
) -> dict[str, str]:
    return {
        "path": path,
        "responsibility": "r",
        "authority": "a",
        "state": "s",
        "disposition": disposition,
        "target": f"doc/{path}" if target is None else target,
        "conversion": conversion,
        "justification": "j",
        "risks": "",
        "tests": "t",
    }


VIEW_DOCUMENT = (
    "======\nMatriz\n======\n\n.. document-disposition:start\n\n"
    ".. document-disposition:end\n"
)


def view_file(path: Path) -> Path:
    """Documento RST con las marcas de la vista."""
    path.write_text(VIEW_DOCUMENT, "utf-8")
    return path


def matrix_rows(path: Path) -> dict[str, list[str]]:
    """Celdas sin marcas de la tabla completa de la vista, por ruta."""
    from tools.documentation.rst_reader import read_rst

    tables = read_rst(path.read_text("utf-8"), path).regions["document-disposition"]
    return {cells[0]: cells for cells in tables[1].cells()}


def run(
    repository: Path, data: Path, output: Path | None = None, *options: str
) -> subprocess.CompletedProcess[str]:
    command = [sys.executable, "-m", MODULE, "--repository", str(repository)]
    command += list(options)
    command += ["--data", str(data)]
    if output:
        command += ["--output", str(output)]
    return subprocess.run(command, capture_output=True, text=True, check=False)


def test_a_complete_matrix_passes_and_measures_references(
    repository: Path, tmp_path: Path
) -> None:
    data = write_data(tmp_path / "d.csv", rows_of())
    output = view_file(tmp_path / "out.rst")

    result = run(repository, data, output)

    assert result.returncode == 0, result.stdout
    cells = matrix_rows(output)["area/guide.rst"]
    assert cells[5] == "README.md, scripts/tool.py"
    assert cells[6] == "2"
    assert cells[7] == "1"


def test_a_missing_document_fails(repository: Path, tmp_path: Path) -> None:
    data = write_data(tmp_path / "d.csv", [row("conf.py"), row("index.rst")])

    result = run(repository, data)

    assert result.returncode == 1
    assert "missing row: area/guide.rst" in result.stdout


def test_an_unknown_disposition_fails(repository: Path, tmp_path: Path) -> None:
    rows = rows_of(row("area/guide.rst", disposition="KEEP"))

    result = run(repository, write_data(tmp_path / "d.csv", rows))

    assert result.returncode == 1
    assert "unknown disposition 'KEEP'" in result.stdout


def test_a_move_without_target_fails(repository: Path, tmp_path: Path) -> None:
    rows = rows_of(row("area/guide.rst", target=""))

    result = run(repository, write_data(tmp_path / "d.csv", rows))

    assert result.returncode == 1
    assert "MOVE without target: area/guide.rst" in result.stdout


def test_a_deferred_document_needs_no_target(repository: Path, tmp_path: Path) -> None:
    rows = rows_of(row("area/guide.rst", disposition="DEFER", target=""))

    assert run(repository, write_data(tmp_path / "d.csv", rows)).returncode == 0


def test_an_empty_documentation_is_refused(tmp_path: Path) -> None:
    empty = tmp_path / "empty"
    empty.mkdir()
    subprocess.run(["git", "init", "-q", str(empty)], check=True)

    result = run(empty, write_data(tmp_path / "d.csv", []))

    assert result.returncode == 2
    assert "REFUSED" in result.stdout


def test_another_documentation_root_is_measured(tmp_path: Path) -> None:
    root = tmp_path / "repository"
    for name, text in DOCUMENTS.items():
        name = name.replace("doc/", "docs/source/")
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text(text.replace("doc/", "docs/source/"), "utf-8")
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    subprocess.run(["git", "-C", str(root), "add", "."], check=True)
    data = write_data(tmp_path / "d.csv", rows_of())
    output = view_file(tmp_path / "out.rst")

    assert run(root, data, output).returncode == 2
    result = run(root, data, output, "--root", "docs/source")

    assert result.returncode == 0, result.stdout
    assert "population: 3" in result.stdout
    assert matrix_rows(output)["area/guide.rst"][5] == "README.md, scripts/tool.py"


def test_the_matrix_is_written_whole_when_the_document_has_no_markers(
    repository: Path, tmp_path: Path
) -> None:
    data = write_data(tmp_path / "d.csv", rows_of())
    marked, whole = view_file(tmp_path / "marked.rst"), tmp_path / "whole.rst"

    assert run(repository, data, marked).returncode == 0
    assert run(repository, data, whole).returncode == 0

    view = marked.read_text("utf-8").split(".. document-disposition:start\n\n")[1]
    assert (
        whole.read_text("utf-8")
        == view.split("\n\n.. document-disposition:end")[0] + "\n"
    )


@pytest.mark.parametrize("option", ["--output", "--check-output"])
def test_a_markdown_view_is_refused(
    repository: Path, tmp_path: Path, option: str
) -> None:
    data = write_data(tmp_path / "d.csv", rows_of())
    view = tmp_path / "view.md"
    command = [sys.executable, "-m", MODULE, "--repository", str(repository)]
    command += ["--data", str(data), option, str(view)]

    result = subprocess.run(command, capture_output=True, text=True, check=False)

    assert result.returncode == 2
    assert "REFUSED" in result.stdout and "written in .rst" in result.stdout
    assert not view.exists()


def test_rst_documents_are_measured_with_their_references(tmp_path: Path) -> None:
    root = tmp_path / "repository"
    documents = {
        "doc/conf.py": "",
        "doc/index.rst": "======\nInicio\n======\n\nVer :doc:`area/guide`.\n",
        "doc/area/guide.rst": "====\nGuía\n====\n\nVolver a :doc:`/index`.\n",
        "README.md": "# Proyecto\n\n[Guía](doc/area/guide.rst)\n",
    }
    for name, text in documents.items():
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text(text, "utf-8")
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    subprocess.run(["git", "-C", str(root), "add", "."], check=True)
    rows = [row("conf.py"), row("index.rst"), row("area/guide.rst")]
    data = write_data(tmp_path / "d.csv", rows)
    output = view_file(tmp_path / "out.rst")

    result = run(root, data, output, "--root", "doc")

    assert result.returncode == 0, result.stdout
    lines = matrix_rows(output)
    guide = lines["area/guide.rst"]
    index = lines["index.rst"]
    assert guide[3] == "reStructuredText"
    assert (guide[6], guide[7]) == ("2", "1")  # entrantes: índice y README
    assert (index[6], index[7]) == ("1", "1")


@pytest.mark.parametrize(
    ("disposition", "target", "conversion", "message"),
    [
        ("MOVE", "doc/index.rst", "NONE", None),
        ("MOVE", "doc/index.rst", "CONVERTED", None),
        ("REPLACE", "doc/index.rst", "CONVERTED", None),
        ("MOVE", "doc/index.md", "NONE", "NONE keeps the suffix .rst: index.rst"),
        ("MOVE", "doc/index.md", "CONVERTED", "CONVERTED needs an .rst document"),
        ("MOVE", "doc/index.rst", "CONVERT", "unknown conversion 'CONVERT': index.rst"),
        ("MOVE", "doc/index.rst", "MAYBE", "unknown conversion 'MAYBE': index.rst"),
    ],
)
def test_the_conversion_must_agree_with_the_target(
    repository: Path,
    tmp_path: Path,
    disposition: str,
    target: str,
    conversion: str,
    message: str | None,
) -> None:
    rows = rows_of(row("index.rst", disposition, target, conversion))

    result = run(repository, write_data(tmp_path / "d.csv", rows))

    assert result.returncode == (0 if message is None else 1), result.stdout
    if message:
        assert message in result.stdout


def test_the_view_shows_the_conversion(repository: Path, tmp_path: Path) -> None:
    rows = rows_of(row("index.rst", "MOVE", "doc/index.rst", "CONVERTED"))
    output = view_file(tmp_path / "out.rst")

    assert run(repository, write_data(tmp_path / "d.csv", rows), output).returncode == 0

    text = output.read_text("utf-8")
    assert "     - Conversión\n" in text
    assert matrix_rows(output)["index.rst"][9:11] == ["doc/index.rst", "CONVERTED"]


def test_a_converted_document_is_listed_by_its_rst_path(tmp_path: Path) -> None:
    root = tmp_path / "repository"
    for name, text in {
        "doc/index.rst": "======\nInicio\n======\n",
        "README.md": "# Proyecto\n\n[Inicio](doc/index.rst)\n",
    }.items():
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text(text, "utf-8")
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    subprocess.run(["git", "-C", str(root), "add", "."], check=True)
    rows = [row("index.rst", "MOVE", "doc/index.rst", "CONVERTED")]

    result = run(root, write_data(tmp_path / "d.csv", rows), None, "--root", "doc")

    assert result.returncode == 0, result.stdout


def test_a_stale_view_fails_the_check(repository: Path, tmp_path: Path) -> None:
    data = write_data(tmp_path / "d.csv", rows_of())
    view = view_file(tmp_path / "view.rst")
    assert run(repository, data, view).returncode == 0

    fresh = run(repository, data, None, "--check-output", str(view))
    view.write_text(view.read_text("utf-8").replace("guide", "guía", 1), "utf-8")
    stale = run(repository, data, None, "--check-output", str(view))

    assert fresh.returncode == 0, fresh.stdout
    assert stale.returncode == 1
    assert "view out of date" in stale.stdout
