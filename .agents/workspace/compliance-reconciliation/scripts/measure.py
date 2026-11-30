"""Measure the reconciliation of apartados and obligations.

Usage: python3 -I measure.py MATRIX UPLOADS_DIR
Apartados are counted from the instruction texts ("## N." headings), not
from the matrix, so the matrix cannot hide a missing apartado.
"""

import collections
import pathlib
import re
import sys

INSTRUCTIONS = {
    "I100": "90b5a5ce-INSTRUCCI_N_OPERATIVA___ehangor_-_Versi_n_1.0.0",
    "I110": "ae50ac15-INSTRUCCI_N_OPERATIVA___ehangor_1.1.0",
    "I111": "537a7a02-INSTRUCCI_N_OPERATIVA___ehangor_1.1.1",
    "I120": "ee067e4e-INSTRUCCI_N_OPERATIVA___ehangor_1.2.0",
}
STATES = ("SATISFIED", "PARTIAL", "PENDING", "DEFERRED", "NOT_VERIFIED",
          "NONCOMPLIANT", "NOT_APPLICABLE")
HEADING = re.compile(r"^## (?:\*\*)?(\d+)\. ", re.M)
ROW_ID = re.compile(r"^(I\d{3})-(\d{2,3})([a-z]?)$")


def rows_between(text, start, end):
    body = text.split(start, 1)[1].split(end, 1)[0]
    return [[c.strip() for c in l.strip().strip("|").split("|")]
            for l in body.splitlines() if l.startswith("| I")]


def main():
    matrix = pathlib.Path(sys.argv[1]).read_text("utf-8")
    uploads = pathlib.Path(sys.argv[2])
    rows = rows_between(matrix, "<!-- compliance-obligations:start -->",
                        "<!-- compliance-obligations:end -->")
    corr = rows_between(matrix, "### 4.1 ", "\n## 5. ")
    problems = []
    total = collections.Counter()
    for prefix, name in INSTRUCTIONS.items():
        numbers = [int(n) for n in HEADING.findall((uploads / name).read_text("utf-8"))]
        if numbers != list(range(1, len(numbers) + 1)):
            problems.append(f"{prefix}: headings not consecutive")
        apartados = {f"{prefix}-{n:02d}" for n in numbers}
        mine = [r for r in rows if r[0].startswith(prefix + "-")]
        by_apartado = collections.defaultdict(list)
        for r in mine:
            m = ROW_ID.match(r[0])
            by_apartado[f"{m[1]}-{int(m[2]):02d}"].append(m[3])
        for apartado, suffixes in by_apartado.items():
            if apartado not in apartados:
                problems.append(f"{apartado}: row for a missing apartado")
            if len(suffixes) > 1 and "" in suffixes:
                problems.append(f"{apartado}: suffixed rows and a bare row")
            if len(suffixes) == 1 and suffixes[0]:
                problems.append(f"{apartado}: a single row with a suffix")
        treatments = {}
        for c in corr:
            if c[0].startswith(prefix + "-"):
                if c[0] in treatments:
                    problems.append(f"{c[0]}: listed twice in 4.1")
                treatments[c[0]] = c[3]
        without = {a for a, t in treatments.items() if t.startswith("Sin obligación propia")}
        context = {a for a, t in treatments.items() if t == "Sin obligación propia: contexto"}
        reiterated = {a for a, t in treatments.items() if t == "Reiterada"}
        partial = {a for a, t in treatments.items() if t == "Reiterada en parte"}
        for a in treatments:
            if a not in apartados:
                problems.append(f"{a}: correspondence for a missing apartado")
        for a in without | reiterated:
            if a in by_apartado:
                problems.append(f"{a}: has rows but is listed as without own row")
        for a in partial:
            if a not in by_apartado:
                problems.append(f"{a}: partially reiterated without own row")
        missing = apartados - set(by_apartado) - without - reiterated
        problems += [f"{a}: neither a row nor a correspondence" for a in sorted(missing)]
        states = collections.Counter(r[5].strip("`") for r in mine)
        subdivided = sum(1 for s in by_apartado.values() if len(s) > 1)
        max_rows = max(len(s) for s in by_apartado.values())
        print(f"{prefix}: apartados={len(apartados)} con_fila={len(by_apartado)} "
              f"obligaciones={len(mine)} subdivididos={subdivided} max_por_apartado={max_rows} "
              f"sin_obligacion={len(without)} (contexto={len(context)}, criterio={len(without)-len(context)}) "
              f"reiterados={len(reiterated)} reiterados_en_parte={len(partial)}")
        print("   estados:", ", ".join(f"{s}={states[s]}" for s in STATES))
        total.update({"apartados": len(apartados), "obligaciones": len(mine),
                      "sin_obligacion": len(without), "reiterados": len(reiterated),
                      "reiterados_en_parte": len(partial), "con_fila": len(by_apartado)})
        total.update({f"st_{s}": states[s] for s in STATES})
    print("TOTAL:", dict(total))
    print("PROBLEMS:", problems or "none")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
