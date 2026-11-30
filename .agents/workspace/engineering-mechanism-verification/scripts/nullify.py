"""Controles de anulación: anular, ejecutar la suite afectada, restaurar."""
import re, subprocess, sys, json
from pathlib import Path
ROOT = Path("/tmp/wt121-engineering")
T = "tests/tools"
CONTROLS = [
 ("rst-reader-refuses-warnings", "tools/documentation/rst_reader.py", "    if messages.getvalue().strip():\n", "    if False:\n", [f"{T}/documentation/test_document_readers.py", f"{T}/requirements/test_rst_negative_cases.py", f"{T}/documentation/test_check_links.py"]),
 ("rst-include-supported", "tools/documentation/rst_reader.py", '"file_insertion_enabled": True', '"file_insertion_enabled": False', [f"{T}/requirements/test_markdown_rst_equivalence.py", f"{T}/documentation/test_document_readers.py"]),
 ("rst-regions-read", "tools/documentation/rst_reader.py", '        text = node.astext().strip()\n        if not text.endswith', '        return\n        text = node.astext().strip()\n        if not text.endswith', [f"{T}/requirements/test_markdown_rst_equivalence.py", f"{T}/documentation/test_document_readers.py", f"{T}/documentation/test_generated_sections.py"]),
 ("flow-mark-is-a-literal", "tools/requirements/requirements_sources.py", "if len(segments) > 1 and segments[1].kind == LITERAL", "if len(segments) > 1", [f"{T}/requirements/test_rst_negative_cases.py", f"{T}/requirements/test_check_requirements_model.py"]),
 ("empty-population-refused", "tools/requirements/requirements_sources.py", "        if summary[name] == 0\n", "        if False\n", [f"{T}/requirements/test_rst_negative_cases.py"]),
 ("title-matches-file", "tools/requirements/requirements_sources.py", "    if document.path.name[3:5] != identifier.group(1)[3:]:", "    if False:", [f"{T}/requirements/test_rst_negative_cases.py"]),
 ("basic-flow-has-steps", "tools/requirements/requirements_sources.py", "    if not counts.steps:\n", "    if False:\n", [f"{T}/requirements/test_rst_negative_cases.py"]),
 ("uniform-tables", "tools/requirements/requirements_sources.py", "        if matches and table.malformed:", "        if False:", [f"{T}/requirements/test_rst_negative_cases.py"]),
 ("one-format-per-artifact", "tools/documentation/source_documents.py", "    if len(found) > 1:", "    if False:", [f"{T}/requirements/test_rst_negative_cases.py", f"{T}/documentation/test_document_readers.py"]),
 ("unrecognized-format", "tools/documentation/source_documents.py", "    if others:", "    if False:", [f"{T}/requirements/test_rst_negative_cases.py", f"{T}/documentation/test_document_readers.py"]),
 ("structural-comparison", "tools/requirements/requirements_sources.py", "    return [] if first == second else", "    return [] if True else", [f"{T}/requirements/test_markdown_rst_equivalence.py"]),
 ("rst-view-markers", "tools/documentation/generated_sections.py", '    if format == RST:\n        return f".. {name}:start", f".. {name}:end"', '    if False:\n        return f".. {name}:start", f".. {name}:end"', [f"{T}/requirements/test_markdown_rst_equivalence.py", f"{T}/documentation/test_generated_sections.py", f"{T}/documentation/test_document_disposition.py", f"{T}/research/test_reference_inventory.py"]),
 ("view-format-by-suffix", "tools/documentation/generated_sections.py", '    return RST if path.suffix == ".rst" else MARKDOWN', '    return MARKDOWN', [f"{T}/requirements/test_markdown_rst_equivalence.py", f"{T}/documentation/test_generated_sections.py", f"{T}/documentation/test_document_disposition.py", f"{T}/research/test_reference_inventory.py"]),
 ("label-unique-across-documents", "tools/documentation/check_links.py", "        if len(owners) > 1:", "        if False:", [f"{T}/documentation/test_check_links.py"]),
 ("rst-references-checked", "tools/documentation/check_links.py", '        if reference.kind == "ref" and reference.target.lower() not in self.labels:', '        if False:', [f"{T}/documentation/test_check_links.py"]),
 ("docs-gate-runs-links", "tools/verification/run_checks.py", '("docs", (LINKS_COMMAND, DOCS_COMMAND)),', '("docs", (DOCS_COMMAND,)),', [f"{T}/verification/test_run_checks.py"]),
 ("ffmpeg-classification", "tests/populations.py", "    return nodeid.split(\"[\", 1)[0] in FFMPEG_TESTS or bool(", "    return False and bool(", ["tests/test_populations.py"]),
 ("conf-reads-rst", "docs/source/conf.py", 'source_suffix = {".md": "markdown", ".rst": "restructuredtext"}', 'source_suffix = {".md": "markdown"}', ["tests/documentation/test_documentation_build.py"]),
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
json.dump(results, open("/tmp/eng121-scratch/nullify.json", "w"), indent=1)
