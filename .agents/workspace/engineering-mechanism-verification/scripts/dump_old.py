"""Volcado de la extracción del verificador en 267451a (diferencial)."""
import json, sys
from dataclasses import asdict
from pathlib import Path
import tools.requirements.check_requirements_model as m
from tools.documentation.generated_sections import marked_rows
root = Path.cwd()
out = {}
rows = m.use_case_rows(root)
out["use_cases"] = [{**{k: v for k, v in asdict(r).items() if k != "states"}, "states": dict(r.states)} for r in rows]
reqs, steps = m.functional_requirements(root)
out["fr"] = [asdict(r) for r in reqs]; out["steps"] = steps
out["defined"] = {k: sorted(v) for k, v in m.defined_identifiers(root).items()}
out["dups"] = m.duplicate_definition_problems(root)
out["idprobs"] = m.identifier_problems(root)
out["links"] = m.link_problems(root)
out["trace"] = [[t.use_case.identifier, t.business, t.processes, t.capabilities] for t in m.traceability_rows(root)]
out["pending"] = [sorted(x) for x in m.pending_identifiers(root)]
out["planning_context"] = [sorted(x) for x in m.planning_context(root)]
d = (root / m.document_path(m.DESIGN)).read_text("utf-8")
out["realization"] = m.marked_table_rows(d, m.REALIZATION_TABLE)
out["applicability"] = m.marked_table_rows(d, m.APPLICABILITY_TABLE)
p = (root / m.document_path(m.PLAN)).read_text("utf-8")
out["deps"] = marked_rows(p, m.DEPENDENCY_TABLE); out["coverage"] = marked_rows(p, m.COVERAGE_TABLE)
g = (root / m.document_path(m.GOVERNANCE)).read_text("utf-8")
out["decisions"] = marked_rows(g, m.DECISION_TABLE)
out["matrix"] = m.completeness_matrix(root)
out["catalog"] = m.functional_requirements_catalog(root)
out["tmatrix"] = m.traceability_matrix(root)
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1, sort_keys=True)
print(len(rows), sum(r.alternatives + r.exceptions for r in rows), steps, len(reqs), {k: len(v) for k, v in out["defined"].items()}, sum(r.criteria for r in rows))
