COMPLIANCE_PATH = "docs/source/project-management/compliance-matrix.md"
COMPLIANCE = """# Cumplimiento

<!-- compliance-scopes:start -->
<!-- compliance-scopes:end -->

<!-- compliance-obligations:start -->
| Id | Procedencia | Tipo | Obligación | Ámbito | Estado | Evidencia | Pendiente |
|---|---|---|---|---|---|---|---|
| I100-01 | 1.0.0, §1 | Apartado | Objetivo | Propósito | `NOT_APPLICABLE` | — | — |
| I100-02 | 1.0.0, §2 | Obligación | Identidad | Identidad | `SATISFIED` | ADR | — |
| I100-03 | 1.0.0, §3 | Obligación | Nombre | Identidad | `SATISFIED` | ADR | — |
<!-- compliance-obligations:end -->
"""



#----
def set_obligation_state(repository: Path, identifier: str, state: str) -> None:
    path = repository / COMPLIANCE_PATH
    lines = path.read_text("utf-8").splitlines()
    for index, line in enumerate(lines):
        if line.startswith(f"| {identifier} |"):
            cells = line.split("|")
            cells[6] = f" {state} "
            lines[index] = "|".join(cells)
    path.write_text("\n".join(lines) + "\n", "utf-8")


@pytest.mark.parametrize(
    ("states", "expected"),
    [
        (["SATISFIED", "SATISFIED"], "SATISFIED"),
        (["SATISFIED", "PARTIAL"], "PARTIAL"),
        (["SATISFIED", "PENDING", "PARTIAL"], "PENDING"),
        (["DEFERRED", "SATISFIED"], "DEFERRED"),
        (["PARTIAL", "NONCOMPLIANT", "PENDING"], "NONCOMPLIANT"),
        (["NOT_APPLICABLE", "SATISFIED"], "SATISFIED"),
        (["NOT_APPLICABLE"], "NOT_APPLICABLE"),
    ],
)
def test_a_scope_takes_the_most_severe_state_of_its_obligations(
    states: list[str], expected: str
) -> None:
    assert load_script().consolidated_state(states) == expected


def test_the_scope_view_is_derived_from_the_obligations(repository: Path) -> None:
    text = (repository / COMPLIANCE_PATH).read_text("utf-8")

    assert "| Identidad | 2 | 2 | 2 | 0 | 0 | 0 | `SATISFIED` |" in text
    assert "| Propósito | 1 | 0 | 0 | 0 | 0 | 0 | `NOT_APPLICABLE` |" in text


def test_a_pending_obligation_makes_its_scope_pending(repository: Path) -> None:
    set_obligation_state(repository, "I100-03", "`PENDING`")

    assert "compliance-scopes is out of date" in check(repository).stdout
    subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(repository), "--write"],
        check=True,
        capture_output=True,
        timeout=60,
    )
    text = (repository / COMPLIANCE_PATH).read_text("utf-8")
    assert "| Identidad | 2 | 2 | 1 | 0 | 0 | 1 | `PENDING` |" in text
    assert check(repository).returncode == 0


def test_an_unknown_compliance_state_fails(repository: Path) -> None:
    set_obligation_state(repository, "I100-02", "`DONE`")

    assert "I100-02 has unknown state" in check(repository).stdout


def test_an_obligation_listed_twice_fails(repository: Path) -> None:
    path = repository / COMPLIANCE_PATH
    text = path.read_text("utf-8")
    row = next(line for line in text.splitlines() if line.startswith("| I100-02 |"))
    path.write_text(text.replace(row, f"{row}\n{row}"), "utf-8")

    assert "I100-02 is listed 2 times" in check(repository).stdout


def test_an_empty_obligation_table_fails(repository: Path) -> None:
    path = repository / COMPLIANCE_PATH
    kept = [
        line
        for line in path.read_text("utf-8").splitlines()
        if not line.startswith("| I100-")
    ]
    path.write_text("\n".join(kept) + "\n", "utf-8")

    assert "compliance-obligations has no obligation" in check(repository).stdout


