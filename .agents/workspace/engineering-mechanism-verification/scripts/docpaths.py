import pathlib, re, sys
EXPERIMENTS = {"architecture_inventory.py","requirements_qualification.py","process_tree_termination.py","execution_alternatives.py"}
RESEARCH = {"reference_inventory.py","predecessor_disposition.py","android_17_absence_searches.sh"}
ORDERED = [
 ("uv run python scripts/run_checks.py", "uv run python -m tools.verification.run_checks"),
 ("uv run python scripts/check_requirements_model.py", "uv run python -m tools.requirements.check_requirements_model"),
 ("uv run python scripts/check_commit_message.py", "uv run python tools/repository/check_commit_message.py"),
 ("python -m scripts.git_hooks", "python -m tools.repository.git_hooks"),
 ("uv run python scripts/experiments/document_disposition.py", "uv run python -m tools.documentation.document_disposition"),
 ("scripts.check_requirements_model.github_anchor", "tools.documentation.anchors.github_anchor"),
 ("scripts/run_checks.py", "tools/verification/run_checks.py"),
 ("scripts/check_requirements_model.py", "tools/requirements/check_requirements_model.py"),
 ("scripts/check_commit_message.py", "tools/repository/check_commit_message.py"),
 ("scripts/git_hooks.py", "tools/repository/git_hooks.py"),
 ("scripts/hooks/", ".githooks/"),
 ("scripts/experiments/document_disposition.py", "tools/documentation/document_disposition.py"),
 ("tests/test_acquire_ffmpeg.py", "tests/scripts/test_acquire_ffmpeg.py"),
 ("tests/test_check_requirements_model.py", "tests/tools/requirements/test_check_requirements_model.py"),
 ("tests/test_documentation_build.py", "tests/documentation/test_documentation_build.py"),
 ("tests/test_git_hooks.py", "tests/tools/repository/test_git_hooks.py"),
]
def fix(line):
    for a,b in ORDERED:
        line = line.replace(a,b)
    def exp(m):
        name = m.group(1)
        area = "experiments" if name in EXPERIMENTS else "research" if name in RESEARCH else None
        if area is None: raise SystemExit(f"unknown {name}")
        return f"tools/{area}/{name}"
    return re.sub(r"scripts/experiments/([a-z0-9_]+\.(?:py|sh))", exp, line)
# file -> list of line numbers (1-based) or "all"
for spec in sys.argv[1:]:
    path, _, lines = spec.partition(":")
    p = pathlib.Path(path); text = p.read_text().split("\n")
    targets = range(1, len(text)+1) if not lines else [int(x) for x in lines.split(",")]
    changed = 0
    for n in targets:
        new = fix(text[n-1])
        if new != text[n-1]:
            text[n-1] = new; changed += 1
        elif lines:
            raise SystemExit(f"{path}:{n} unchanged: {text[n-1][:120]}")
    p.write_text("\n".join(text))
    print(path, changed)
