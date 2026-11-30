import json, sys
from pathlib import Path
from tools.requirements import requirements_sources as s
from tools.requirements import check_requirements_model as m
from tools.requirements.iteration_plan import horizons
from tools.requirements.decision_register import pending_decisions, register_rows
from tools.documentation.check_links import link_problems
from tools.documentation.generated_sections import render_view
src = s.Sources(Path.cwd())
out = {}
rows = s.use_case_rows(src)
out["use_cases"] = [{"identifier": r.identifier, "definition": r.definition, "alternatives": r.alternatives, "exceptions": r.exceptions, "states": dict(r.states), "conditioned": r.conditioned, "proposed": r.proposed, "verification": r.verification, "problems": r.problems, "pending_flows": r.pending_flows, "proposed_flows": r.proposed_flows, "basic_pending": r.basic_pending, "rules": r.rules, "supplementary": r.supplementary, "criteria": r.criteria, "needs_windows": r.needs_windows} for r in rows]
reqs, steps = s.functional_requirements(src)
out["fr"] = [{"identifier": r.identifier, "use_case": r.use_case, "step": r.step, "capability": s.capability_markdown(r), "definition": r.definition, "basic_pending": r.basic_pending} for r in reqs]; out["steps"] = steps
out["defined"] = {k: sorted(v) for k, v in s.defined_identifiers(src).items()}
out["dups"] = m.duplicate_definition_problems(src)
out["idprobs"] = m.identifier_problems(src)
out["links"] = list(link_problems(Path.cwd()))
out["trace"] = [[t[0].identifier, t[1], t[2], t[3]] for t in m.traceability_rows(src)]
out["pending"] = [sorted(x) for x in s.pending_identifiers(src)]
out["planning_context"] = [sorted(horizons(src)), sorted(pending_decisions(src))]
d = src.document(s.DESIGN)
out["realization"] = s.region_rows(d, "uc-realization", use_cases_only=True)
out["applicability"] = s.region_rows(d, "platform-applicability", use_cases_only=True)
p = src.document(s.PLAN)
out["deps"] = s.region_rows(p, "e3-dependencies"); out["coverage"] = s.region_rows(p, "e3-coverage")
out["decisions"] = register_rows(src)
out["matrix"] = render_view(m.completeness_matrix(src), "markdown")
out["catalog"] = render_view(m.functional_requirements_catalog(src), "markdown")
out["tmatrix"] = render_view(m.traceability_matrix(src), "markdown")
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1, sort_keys=True)
