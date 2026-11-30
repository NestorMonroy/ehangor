"""Mide estados reales en los catálogos de ehangor (solo lectura)."""
import re, sys
from collections import Counter
from pathlib import Path
root = Path(sys.argv[1]) / "docs/source"
def read(p): return (root / p).read_text("utf-8")
def section(text, title):
    m = re.search(rf"\n## {re.escape(title)}\n(.*?)(?=\n## |\Z)", text, re.S); return m.group(1) if m else ""
# UC
specs = sorted((root/"requirements/use-cases").glob("uc-*.md"))
ucdef = Counter()
for p in specs:
    m = re.search(r"^- \*\*Estado:\*\* ([a-záéíóú]+)", p.read_text("utf-8"), re.M|re.I)
    ucdef[m.group(1).lower() if m else "?"] += 1
print("UC specs", len(specs), dict(ucdef))
model = read("requirements/use-case-model.md")
print("UC retirados en modelo", len(re.findall(r"^\| UC-\d\d \|.*\*\*Retirado\*\*", model, re.M)))
flows = Counter(); fb = Counter(); cond = 0; prop = 0
for p in specs:
    t = p.read_text("utf-8")
    for kind, title in (("A","Flujos alternativos"),("E","Excepciones")):
        for line in re.findall(r"^- \*\*[AE]\d+\..*$", section(t, title), re.M):
            m = re.search(r"`\[estado: ([a-z ]+?)(; condicionado)?(; propuesto)?\]`", line)
            flows[(kind, m.group(1) if m else "SIN MARCA")] += 1
            if m and m.group(2): cond += 1
            if m and m.group(3): prop += 1
    m = re.search(r"Implementación: ([a-z]+)", t)
print("flow states", sorted(flows.items()), "condicionados", cond, "propuestos", prop)
crit = sum(len(re.findall(r"^\d+\. ", section(p.read_text('utf-8'), "Criterios de aceptación"), re.M)) for p in specs)
print("criterios de aceptación (items numerados)", crit)
# BR
br = read("requirements/business-rules.md")
for title in ["1. Reglas vigentes","2. Reglas aprobadas sin implementar","4. Reglas retiradas","5. Reglas propuestas","Reglas de la validación"]:
    s = section(br, title)
    print("BR", title, len(re.findall(r"^\| (?:BR|VBR)-\d\d", s, re.M)), "rows-with-id")
print("BR types", Counter(re.findall(r"^\| BR-\d\d \| ([CD]) \|", br, re.M)))
# SUP
sup = read("requirements/supplementary-specification.md")
rows = re.findall(r"^\| (SUP-[A-Z]+\d\d) \| (.*)$", sup, re.M)
st = Counter()
for i, r in rows:
    m = re.match(r"\*\*([^*]+)\*\*", r)
    st[m.group(1).strip(" :") if m else "(sin marca: vigente)"] += 1
print("SUP", len(rows), sorted(st.items(), key=lambda x:-x[1]))
print("SUP por categoría", Counter(re.match(r"SUP-([A-Z]+)", i).group(1) for i,_ in rows))
# D
gov = read("project-management/governance.md")
d = re.findall(r"^\| (D-\d+) \|.*\| ([^|]+) \|$", section(gov, "8. Registro de decisiones"), re.M)
print("D", len(d), Counter(s.strip() for _, s in d))
# R
risk = read("project-management/risk-list.md")
rr = {}
for i, s in re.findall(r"^\| (R-\d\d) \| ([^|]+) \|", risk, re.M):
    rr.setdefault(i, s.strip())
print("R ids", len(rr), Counter(rr.values()))
# H/S
tr = section(read("requirements/traceability.md"), "6. Solicitudes de cambio y hallazgos")
hs = re.findall(r"^\| ([HS]-\d\d) \| ([^|]+) \|", tr, re.M)
print("H/S", len(hs), Counter(i[0] for i,_ in hs), Counter(t.strip() for _,t in hs))
# OBJ/BReq
print("OBJ", len(re.findall(r"^\| OBJ-\d\d", read("business/business-objectives.md"), re.M)))
print("BReq", len(re.findall(r"^\| BReq-\d\d", read("requirements/business-requirements.md"), re.M)))
# ADR
adr = Counter()
for p in sorted((root/"architecture/decisions").glob("adr-*.md")):
    m = re.search(r"^(?:- )?\*\*Estado:?\*\*:? ?([^\n.(;]+)", p.read_text("utf-8"), re.M)
    adr[m.group(1).strip() if m else "?"] += 1
print("ADR", sum(adr.values()), adr)
# failure conditions, actors, processes, capabilities
print("P", sorted(set(re.findall(r"\bP[1-9]\b", read("analysis/processes.md")))))
print("C", len(set(re.findall(r"\bC\d\d\b", read("analysis/capabilities.md")))))
print("G", sorted(set(re.findall(r"\bG-\d\d\b", read("analysis/behavior-models.md")))))
print("A-", sorted(set(re.findall(r"\bA-\d\d\b", read("analysis/domain-model.md")))))
