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
    "doc/index.md": "# Inicio\n\n[Guía](area/guide.md#uno)\n",
    "doc/area/guide.md": "# Guía\n\n[Inicio](../index.md)\n",
    "README.md": "# Proyecto\n\n[Guía](doc/area/guide.md)\n",
    "scripts/tool.py": 'GUIDE = "doc/area/guide.md"\n',
}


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
    data = write_data(tmp_path / "d.csv", [row("index.md"), row("area/guide.md")])
    output = tmp_path / "out.md"

    result = run(repository, data, output)

    assert result.returncode == 0, result.stdout
    guide = next(
        line
        for line in output.read_text("utf-8").splitlines()
        if "area/guide.md" in line
    )
    cells = [cell.strip() for cell in guide.split("|")]
    assert cells[6] == "`README.md`, `scripts/tool.py`"
    assert cells[7] == "2"
    assert cells[8] == "1"


def test_a_missing_document_fails(repository: Path, tmp_path: Path) -> None:
    data = write_data(tmp_path / "d.csv", [row("index.md")])

    result = run(repository, data)

    assert result.returncode == 1
    assert "missing row: area/guide.md" in result.stdout


def test_an_unknown_disposition_fails(repository: Path, tmp_path: Path) -> None:
    rows = [row("index.md"), row("area/guide.md", disposition="KEEP")]

    result = run(repository, write_data(tmp_path / "d.csv", rows))

    assert result.returncode == 1
    assert "unknown disposition 'KEEP'" in result.stdout


def test_a_move_without_target_fails(repository: Path, tmp_path: Path) -> None:
    rows = [row("index.md"), row("area/guide.md", target="")]

    result = run(repository, write_data(tmp_path / "d.csv", rows))

    assert result.returncode == 1
    assert "MOVE without target: area/guide.md" in result.stdout


def test_a_deferred_document_needs_no_target(repository: Path, tmp_path: Path) -> None:
    rows = [row("index.md"), row("area/guide.md", disposition="DEFER", target="")]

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
    data = write_data(tmp_path / "d.csv", [row("index.md"), row("area/guide.md")])
    output = tmp_path / "out.md"

    assert run(root, data, output).returncode == 2
    result = run(root, data, output, "--root", "docs/source")

    assert result.returncode == 0, result.stdout
    assert "population: 2" in result.stdout
    assert "`README.md`, `scripts/tool.py`" in output.read_text("utf-8")


def test_the_matrix_is_written_in_rst_with_the_same_content(
    repository: Path, tmp_path: Path
) -> None:
    from tools.documentation.document_structure import markdown_inline
    from tools.documentation.rst_reader import read_rst

    data = write_data(tmp_path / "d.csv", [row("index.md"), row("area/guide.md")])
    markdown, rst = tmp_path / "out.md", tmp_path / "out.rst"
    rst.write_text(
        "======\nMatriz\n======\n\n.. document-disposition:start\n\n"
        ".. document-disposition:end\n",
        "utf-8",
    )

    assert run(repository, data, markdown).returncode == 0
    assert run(repository, data, rst).returncode == 0

    document = read_rst(rst.read_text("utf-8"), rst)
    tables = document.regions["document-disposition"]
    expected = [
        line.strip("|").split("|")
        for line in markdown.read_text("utf-8").splitlines()
        if line.startswith("| `area/guide.md`")
    ]
    guide = next(r for r in tables[1].cells() if r[0] == "area/guide.md")
    assert [markdown_inline(cell.strip()).plain for cell in expected[0]] == guide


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
    output = tmp_path / "out.md"

    result = run(root, data, output, "--root", "doc")

    assert result.returncode == 0, result.stdout
    lines = {
        line.split(" | ")[0]: line.split(" | ")
        for line in output.read_text("utf-8").splitlines()
        if line.startswith("| `")
    }
    guide = lines["| `area/guide.rst`"]
    index = lines["| `index.rst`"]
    assert guide[3] == "reStructuredText"
    assert (guide[6], guide[7]) == ("2", "1")  # entrantes: índice y README
    assert (index[6], index[7]) == ("1", "1")


@pytest.mark.parametrize(
    ("disposition", "target", "conversion", "message"),
    [
        ("CONVERT", "doc/index.rst", "CONVERT", None),
        ("REPLACE", "doc/index.rst", "CONVERT", None),
        ("MOVE", "doc/index.md", "NONE", None),
        ("MOVE", "doc/index.rst", "NONE", "NONE keeps the suffix .md: index.md"),
        ("CONVERT", "doc/index.md", "CONVERT", "CONVERT needs a Markdown source"),
        ("CONVERT", "", "CONVERT", "CONVERT without target: index.md"),
        ("MOVE", "doc/index.md", "MAYBE", "unknown conversion 'MAYBE': index.md"),
        ("CONVERT", "doc/index.rst", "CONVERTED", "CONVERTED needs an .rst document"),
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
    rows = [row("index.md", disposition, target, conversion), row("area/guide.md")]

    result = run(repository, write_data(tmp_path / "d.csv", rows))

    assert result.returncode == (0 if message is None else 1), result.stdout
    if message:
        assert message in result.stdout


def test_the_view_shows_the_conversion(repository: Path, tmp_path: Path) -> None:
    rows = [
        row("index.md", "CONVERT", "doc/index.rst", "CONVERT"),
        row("area/guide.md"),
    ]
    output = tmp_path / "out.md"

    assert run(repository, write_data(tmp_path / "d.csv", rows), output).returncode == 0

    text = output.read_text("utf-8")
    assert "| Conversión |" in text
    assert "| `doc/index.rst` | `CONVERT` |" in text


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
    rows = [row("index.rst", "CONVERT", "doc/index.rst", "CONVERTED")]

    result = run(root, write_data(tmp_path / "d.csv", rows), None, "--root", "doc")

    assert result.returncode == 0, result.stdout


def test_a_stale_view_fails_the_check(repository: Path, tmp_path: Path) -> None:
    data = write_data(tmp_path / "d.csv", [row("index.md"), row("area/guide.md")])
    view = tmp_path / "view.md"
    assert run(repository, data, view).returncode == 0

    fresh = run(repository, data, None, "--check-output", str(view))
    view.write_text(view.read_text("utf-8").replace("guide", "guía", 1), "utf-8")
    stale = run(repository, data, None, "--check-output", str(view))

    assert fresh.returncode == 0, fresh.stdout
    assert stale.returncode == 1
    assert "view out of date" in stale.stdout
