"""Compara la matriz de cumplimiento Markdown (antes) y RST (después) con los lectores del repositorio.

Uso (desde el worktree de HEAD): python compliance_compare.py OLD_MD NEW_RST
"""
import sys
from collections import Counter
from pathlib import Path

from tools.documentation.source_documents import read_document
from tools.governance import check_compliance as cc
from tools.governance.compliance_changes import CHANGES_TABLE, authorized_changes
from tools.governance.compliance_criteria import CRITERIA_TABLE
from tools.governance.compliance_metrics import compliance_metrics

old = read_document(Path(sys.argv[1]))
new = read_document(Path(sys.argv[2]))

print("regions old:", sorted(old.regions), "\nregions new:", sorted(new.regions))
bad = 0
for name in sorted(set(old.regions) | set(new.regions)):
    ro, rn = cc.region(old, name) or [], cc.region(new, name) or []
    diffs = [(i, a, b) for i, (a, b) in enumerate(zip(ro, rn)) if a != b]
    print(f"{name}: rows old={len(ro)} new={len(rn)} cells old={sum(map(len, ro))} new={sum(map(len, rn))} differing rows={len(diffs)}")
    for i, a, b in diffs[:5]:
        bad += 1
        for k, (x, y) in enumerate(zip(a, b)):
            if x != y:
                print(f"   row {i} col {k}:\n     OLD {x[:300]!r}\n     NEW {y[:300]!r}")
    bad += len(diffs) + abs(len(ro) - len(rn))

rows_o, rows_n = cc.region(old, cc.OBLIGATION_TABLE), cc.region(new, cc.OBLIGATION_TABLE)
ids_o = [r[0] for r in rows_o]
ids_n = [r[0] for r in rows_n]
print("obligation ids equal and same order:", ids_o == ids_n, len(ids_o), "unique", len(set(ids_n)))
print("states old:", Counter(cc.state_of(r[5]) for r in rows_o))
print("states new:", Counter(cc.state_of(r[5]) for r in rows_n))
co, cn = cc.correspondence_rows(old), cc.correspondence_rows(new)
print("correspondence rows equal:", co == cn, len(co), len(cn))
mo = compliance_metrics(rows_o, authorized_changes(cc.table(old, CHANGES_TABLE)), cc.table(old, CRITERIA_TABLE))
mn = compliance_metrics(rows_n, authorized_changes(cc.table(new, CHANGES_TABLE)), cc.table(new, CRITERIA_TABLE))
print("derived metrics equal:", mo == mn)
print("derived scopes equal:", cc.compliance_scopes(rows_o) == cc.compliance_scopes(rows_n))
print("structural problems old/new:", len(cc.structural_problems(old, "old", rows_o)), len(cc.structural_problems(new, "new", rows_n)))
print("TOTAL row differences:", bad)
