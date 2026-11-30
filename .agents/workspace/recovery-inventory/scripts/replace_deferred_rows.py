"""Sustituye las filas DEFERRED del inventario por las disposiciones de la segunda pasada.

Uso: python3 -I replace_deferred_rows.py INVENTORY.tsv CLASSIFIED.tsv
Reescribe INVENTORY.tsv: conserva las filas no diferidas y añade, por cada
directorio examinado, una fila por artefacto conservado y una fila por grupo
(disposición, destino, justificación) para el resto, con recuento y bytes.
"""

# Guion de la segunda pasada de recuperación (c093e1a), conservado tal como
# se ejecutó: sus entradas de /tmp ya no existen y no puede reejecutarse.
# workspace-integrity solo lo formateó con AST idéntico; corregir estas
# reglas cambiaría el AST (§19.6 de la coordinación de agentes).
# ruff: noqa: E501, SIM115

import csv
import sys
from collections import OrderedDict

inventory_path, classified_path = sys.argv[1:3]
rows = list(csv.reader(open(inventory_path, encoding="utf-8"), delimiter="\t"))
header, body = rows[0], rows[1:]
deferred = [r for r in body if r[6] == "DEFERRED"]
kept = [r for r in body if r[6] != "DEFERRED"]
EV130_ROWS = {
    "internal-links-full.json",
    "accepted.json",
    "full-compare.json",
    "lots",
    "rsttools-pilot-accepted.json,",
    "fix",
    "ev130",
}

groups = OrderedDict()
files = []
for r in csv.DictReader(open(classified_path, encoding="utf-8"), delimiter="\t"):
    if r["path"] == "/tmp/obl130/rows130.py":
        continue  # ya tiene fila propia de la primera pasada (compliance-reconciliation)
    if r["disposition"] in ("PRESERVED_AS_EVIDENCE", "PENDING_INTEGRATION"):
        act = r["destination"].split("/", 1)[0]
        name = r["destination"].rsplit("/", 1)[-1]
        files.append(
            [
                act,
                name,
                r["path"],
                r["sha256"],
                "-",
                "NO_REGISTERED_HASH; " + r["evidence"],
                r["disposition"],
                ".agents/workspace/" + r["destination"],
                r["justification"],
            ]
        )
        continue
    blobish = r["evidence"].startswith("Ejecutado (blob")
    key = (
        r["dir"],
        r["disposition"],
        "historia Git (blobs)" if blobish else r["destination"],
        r["justification"],
    )
    g = groups.setdefault(
        key,
        {"n": 0, "bytes": 0, "paths": [], "shas": [], "lines": [0, 0], "blob": blobish},
    )
    g["n"] += 1
    g["bytes"] += int(r["size"]) if r["size"].isdigit() else 0
    g["paths"].append(r["path"])
    g["shas"].append(r["sha256"])
    if "líneas en la historia" in r["evidence"]:
        k, n = r["evidence"].split("líneas en la historia ")[1].split(" ")[0].split("/")
        g["lines"][0] += int(k)
        g["lines"][1] += int(n)

out = []
for (d, disp, dest, why), g in groups.items():
    if g["n"] == 1:
        identity, origin = g["paths"][0].rsplit("/", 1)[-1], g["paths"][0]
        sha = g["shas"][0]
    else:
        identity = f"{d}: {g['n']} archivos"
        sample = ", ".join(p[len("/tmp/" + d + "/") :] for p in g["paths"][:3])
        origin = f"/tmp/{d} ({sample}{', …' if g['n'] > 3 else ''})"
        sha = (
            ",".join(g["shas"])
            if g["n"] <= 3 and all(s != "-" for s in g["shas"])
            else "-"
        )
    if g["blob"]:
        verification = (
            f"Ejecutado (blob Git idéntico; {g['n']} archivos, {g['bytes']} bytes)"
        )
    elif g["lines"][1]:
        verification = f"Inspeccionado ({g['n']} archivos, {g['bytes']} bytes; líneas en la historia {g['lines'][0]}/{g['lines'][1]})"
    else:
        verification = f"Inspeccionado ({g['n']} archivos, {g['bytes']} bytes)"
    out.append(
        ["(sin actividad)", identity, origin, sha, "-", verification, disp, dest, why]
    )

removed = len(deferred)
writer = csv.writer(
    open(inventory_path, "w", encoding="utf-8", newline=""),
    delimiter="\t",
    lineterminator="\n",
)
writer.writerow(header)
for r in kept + files + out:
    writer.writerow(r)
print(
    f"deferred_removed={removed} preserved_rows={len(files)} group_rows={len(out)} total={len(kept) + len(files) + len(out)}"
)
