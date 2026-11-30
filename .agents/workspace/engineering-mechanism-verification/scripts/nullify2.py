"""Controles de anulación: anular, ejecutar la suite afectada, restaurar."""
import re, subprocess, sys, json
from pathlib import Path
ROOT = Path("/tmp/wt121-engineering")
T = "tests/tools"
CONTROLS = [
 ("commit-message-unreadable-refused", "tools/repository/check_commit_message.py", "    except (OSError, UnicodeDecodeError) as error:", "    except ZeroDivisionError as error:", ["tests/tools/repository/test_check_commit_message.py"]),
 ("commit-message-trailers-rejected", "tools/repository/check_commit_message.py", "    if trailers:\n", "    if False:\n", ["tests/tools/repository/test_check_commit_message.py"]),
 ("docs-gate-runs-disposition-and-reports", "tools/verification/run_checks.py", "(LINKS_COMMAND, DISPOSITION_COMMAND, REPORT_IDENTITY_COMMAND, DOCS_COMMAND)", "(LINKS_COMMAND, DOCS_COMMAND)", ["tests/tools/verification/test_run_checks.py"]),
 ("disposition-measures-rst", "tools/documentation/document_disposition.py", '    if document.endswith(".rst"):\n        raw_targets = rst_targets(repository, document)\n    else:', '    if False:\n        raw_targets = rst_targets(repository, document)\n    else:', ["tests/tools/documentation/test_document_disposition.py"]),
]
def run(paths):
    r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", *paths], cwd=ROOT, capture_output=True, text=True)
    m = re.search(r"^(?:(\d+) failed)?(?:, )?(?:(\d+) passed)?.*in [\d.]+s", r.stdout.strip().splitlines()[-1])
    line = r.stdout.strip().splitlines()[-1]
    failed = int(re.search(r"(\d+) failed", line).group(1)) if "failed" in line else 0
    errors = int(re.search(r"(\d+) error", line).group(1)) if "error" in line else 0
    passed = int(re.search(r"(\d+) passed", line).group(1)) if "passed" in line else 0
    return r.returncode, failed + errors, passed, line
results = []
for name, file, old, new, paths in CONTROLS:
    path = ROOT / file
    original = path.read_text("utf-8")
    assert original.count(old) == 1, (name, original.count(old))
    path.write_text(original.replace(old, new), "utf-8")
    try:
        rc, failed, passed, line = run(paths)
    finally:
        path.write_text(original, "utf-8")
    rc2, failed2, passed2, line2 = run(paths)
    results.append((name, file, failed, failed + passed, rc, failed2, passed2, rc2))
    print(f"{name}: nullified -> {failed} of {failed+passed} failed (rc {rc}); restored -> {passed2} passed, {failed2} failed (rc {rc2})", flush=True)
json.dump(results, open("/tmp/eng121-scratch/nullify2.json", "w"), indent=1)
