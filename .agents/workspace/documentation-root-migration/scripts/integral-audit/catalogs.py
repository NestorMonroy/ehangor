"""Catálogos por identificador, extraídos de las unidades de compare_f.py (ambos formatos).

Para cada catálogo: población antes/después, IDs ausentes/añadidos/duplicados,
y comparación del contenido completo de cada fila/elemento, con su sección.
"""

import json
import re
import sys
from collections import Counter, defaultdict

R = json.load(open(sys.argv[1]))


def unsmart(t):
    return (t.replace("«", '"').replace("»", '"').replace("…", "...").replace("–", "--").replace("\\|", "|"))


def rows_by_first_cell(units, pattern, section_filter=None):
    """Filas de tabla cuyo primer campo empieza por el patrón, con la sección vigente."""
    out = []
    section = ""
    for u in units:
        if u["kind"] == "heading":
            section = u["text"]
        if u["kind"] == "row":
            first = re.sub(r"[*`]", "", u["cells"][0]).strip()
            m = re.match(pattern, first)
            if m and (section_filter is None or section_filter(section)):
                out.append((m.group(1), section, tuple(unsmart(c) for c in u["cells"])))
    return out


def catalog(doc, pattern, name, section_filter=None):
    md = rows_by_first_cell(R[doc]["md_units"], pattern, section_filter)
    rs = rows_by_first_cell(R[doc]["rst_units"], pattern, section_filter)
    res = {
        "catalog": name,
        "doc": doc,
        "rows_md": len(md),
        "rows_rst": len(rs),
        "ids_md": len({x[0] for x in md}),
        "ids_rst": len({x[0] for x in rs}),
        "only_md": sorted({x[0] for x in md} - {x[0] for x in rs}),
        "only_rst": sorted({x[0] for x in rs} - {x[0] for x in md}),
        "dup_md": sorted(k for k, v in Counter(x[0] for x in md).items() if v > 1),
        "dup_rst": sorted(k for k, v in Counter(x[0] for x in rs).items() if v > 1),
        "order_equal": [x[0] for x in md] == [x[0] for x in rs],
        "content_equal": md == rs,
        "cells": sum(len(x[2]) for x in rs),
    }
    if md != rs:
        res["content_diffs"] = [(a, b) for a, b in zip(md, rs) if a != b][:10]
    return res


def uc_spec(doc):
    """Especificación de UC: campos, pasos básicos, flujos A/E con estado, criterios."""

    def extract(units):
        sec = ""
        out = defaultdict(list)
        for u in units:
            if u["kind"] == "heading":
                sec = u["text"]
                out["headings"].append(sec)
                continue
            t = unsmart(u["text"])
            if u["kind"] in ("item", "field") and sec == "" or (u["kind"] == "field"):
                out["fields"].append(t)
            if u["kind"] == "item":
                if sec == "Flujo básico" and u.get("number") is not None:
                    out["basic"].append((u["number"], t))
                elif sec in ("Flujos alternativos", "Excepciones"):
                    m = re.match(r"^([AE]\d+)\. (.*?)(?=\[estado)", t)
                    st = re.search(r"\[estado: [^\]]*\]", t)
                    out["flows"].append((m.group(1) if m else t[:20], st.group(0) if st else None, t))
                elif sec == "Criterios de aceptación":
                    out["criteria"].append((u.get("number"), t))
            if u["kind"] == "row":
                out["rows"].append((sec, tuple(unsmart(c) for c in u["cells"])))
        return out

    a, b = extract(R[doc]["md_units"]), extract(R[doc]["rst_units"])
    # campos de cabecera en Markdown: elementos de lista antes del primer encabezado de 2º nivel
    res = {"doc": doc}
    for k in ("headings", "basic", "flows", "criteria", "rows"):
        res[k] = [len(a[k]), len(b[k]), a[k] == b[k]]
    return res, a, b


def md_header_fields(units):
    out = []
    seen_h2 = False
    for u in units:
        if u["kind"] == "heading":
            if u.get("level", 1) >= 2:
                break
            continue
        if u["kind"] == "item" and u.get("depth", 0) == 0:
            out.append(unsmart(u["text"]))
    return out


def rst_header_fields(units):
    out = []
    for u in units:
        if u["kind"] == "heading" and u.get("level", 1) >= 2:
            break
        if u["kind"] == "field":
            out.append(unsmart(u["text"]))
    return out


results = {"catalogs": [], "use_cases": [], "headers": []}
results["catalogs"].append(catalog("requirements/business-rules", r"^(BR-\d+)\b", "BR (business-rules)"))
results["catalogs"].append(catalog("requirements/requirements-classification", r"^(BR-\d+)\b", "BR (classification)"))
results["catalogs"].append(catalog("requirements/business-requirements", r"^(BReq-\d+)\b", "BReq"))
results["catalogs"].append(catalog("requirements/supplementary-specification", r"^(SUP-[A-Z]+\d+)\b", "SUP"))
results["catalogs"].append(catalog("requirements/functional-requirements", r"^(FR-\d+\.\d+)\b", "FR (vista generada y otras tablas)"))
results["catalogs"].append(catalog("requirements/use-case-model", r"^(UC-\d+)\b", "UC (modelo, todas las tablas)"))
results["catalogs"].append(catalog("requirements/traceability", r"^(UC-\d+)\b", "UC (trazabilidad)"))
results["catalogs"].append(catalog("requirements/failure-conditions", r"^(.+)$", "condiciones de fallo (todas las filas)"))
results["catalogs"].append(catalog("requirements/requirements-analysis", r"^(D-\d+|R-\d+|N\d+|H-?\d+)\b", "análisis (filas D/R/N/H)"))

flows_total = Counter()
for d in sorted(R):
    if d.startswith("requirements/use-cases/"):
        res, a, b = uc_spec(d)
        flows_total["basic"] += len(b["basic"])
        flows_total["flows"] += len(b["flows"])
        flows_total["criteria"] += len(b["criteria"])
        flows_total["states"] += sum(1 for f in b["flows"] if f[1])
        flows_total["ucs"] += 1
        results["use_cases"].append(res)
    if not d.startswith("_"):
        hm, hr = md_header_fields(R[d]["md_units"]), rst_header_fields(R[d]["rst_units"])
        if hr:
            results["headers"].append({"doc": d, "md": len(hm), "rst": len(hr), "equal": hm == hr, **({"diff": [(x, y) for x, y in zip(hm, hr) if x != y]} if hm != hr else {})})
results["uc_totals"] = dict(flows_total)
print(json.dumps(results["uc_totals"]))
for c in results["catalogs"]:
    print({k: v for k, v in c.items() if k != "content_diffs"})
    if "content_diffs" in c:
        for x in c["content_diffs"][:3]:
            print("   DIFF", x)
bad = [u for u in results["use_cases"] if not all(u[k][2] for k in ("headings", "basic", "flows", "criteria", "rows"))]
print("UC specs:", len(results["use_cases"]), "with differences:", bad)
badh = [h for h in results["headers"] if not h["equal"] or h["md"] != h["rst"]]
print("header field blocks:", len(results["headers"]), "fields:", sum(h["rst"] for h in results["headers"]), "with differences:", badh)
json.dump(results, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
