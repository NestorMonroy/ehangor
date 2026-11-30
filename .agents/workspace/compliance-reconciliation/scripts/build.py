"""Rewrite the obligations table and the correspondence table of the matrix.

Usage: python3 -I build.py MATRIX DATA_DIR
DATA_DIR holds data100.py, data110.py, data111.py (each optional) with
ROWS (list of 8-tuples) and CORRESPONDENCE (list of 5-tuples).
Instructions without a data module keep their current rows.
"""

import importlib.util
import pathlib
import sys

START = "<!-- compliance-obligations:start -->"
END = "<!-- compliance-obligations:end -->"
CORR_HEADING = "### 4.1 "
NEXT_HEADING = "\n## 5. "
PREFIXES = ("I100", "I110", "I111", "I120")
HEADER = (
    "| Id | Procedencia | Tipo | Obligación | Ámbito | Estado | Evidencia | Pendiente |\n"
    "|---|---|---|---|---|---|---|---|"
)
CORR_HEADER = (
    "| Apartado | Procedencia | Título | Tratamiento | Obligaciones a las que remite |\n"
    "|---|---|---|---|---|"
)


def load(path: pathlib.Path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def cell(value: str) -> str:
    if "|" in value:
        raise SystemExit(f"pipe in cell: {value!r}")
    return value


def main() -> None:
    matrix = pathlib.Path(sys.argv[1])
    data_dir = pathlib.Path(sys.argv[2])
    text = matrix.read_text("utf-8")
    before, rest = text.split(START, 1)
    table, after = rest.split(END, 1)
    old = [line for line in table.splitlines() if line.startswith("| I")]
    lines: list[str] = []
    correspondence: list[str] = []
    extra = {}
    if (data_dir / "data120.py").exists():
        extra = getattr(load(data_dir / "data120.py"), "REITERATED_IN", {})
    for prefix in PREFIXES:
        path = data_dir / f"data{prefix[1:]}.py"
        if path.exists():
            module = load(path)
            for row in module.ROWS:
                if len(row) != 8:
                    raise SystemExit(f"bad row {row[0]}")
                state = row[5]
                if row[0] in extra:
                    row = (row[0], row[1] + f"; reiterada en 1.2.0, {extra[row[0]]}", *row[2:])
                lines.append(
                    "| " + " | ".join(cell(v) for v in (*row[:5], f"`{state}`", *row[6:])) + " |"
                )
            for entry in module.CORRESPONDENCE:
                correspondence.append("| " + " | ".join(cell(v) for v in entry) + " |")
        else:
            lines.extend(line for line in old if line.startswith(f"| {prefix}-"))
    text = before + START + "\n" + HEADER + "\n" + "\n".join(lines) + "\n" + END + after
    head, tail = text.split(CORR_HEADING, 1)
    title, rest = tail.split("\n", 1)
    body, next_part = rest.split(NEXT_HEADING, 1)
    intro = body.split("\n| Apartado |", 1)[0].rstrip("\n")
    body = intro + "\n\n" + CORR_HEADER + "\n" + "\n".join(correspondence) + "\n"
    text = head + CORR_HEADING + title + "\n" + body + NEXT_HEADING + next_part
    matrix.write_text(text, "utf-8")


if __name__ == "__main__":
    main()
