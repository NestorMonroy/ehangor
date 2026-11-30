"""Contención por líneas (>=40 caracteres) de cada archivo escaneado en las historias de ehangor y del predecesor.

Uso: python3 -I contained_lines.py CORPUS_EHANGOR CORPUS_PREDECESOR SCAN.tsv OUT.tsv (corpus: build_corpus.py).
"""

# Guion de la segunda pasada de recuperación (c093e1a), conservado tal como
# se ejecutó: sus entradas de /tmp ya no existen y no puede reejecutarse.
# workspace-integrity solo lo formateó con AST idéntico; corregir estas
# reglas cambiaría el AST (§19.6 de la coordinación de agentes).
# ruff: noqa: D103, E401, E501, E741, I001, SIM115

import ast, csv, sys


def lines(path):
    s = set()
    for l in open(path, encoding="utf-8", errors="replace"):
        l = l.strip()
        if len(l) >= 40:
            s.add(l)
    return s


eh = lines(sys.argv[1])
qm = lines(sys.argv[2])
THIRD = {
    "VidBee-d483045",
    "gt-ref",
    "ref-history",
    "ref-new",
    "ytdlp-new",
    "thyrox-dev",
    "thyrox-pcr",
    "plantuml-dl-gh",
    "plantuml-dl-mvn",
    "ffdl",
    "lvs-aar",
}
out = csv.writer(open(sys.argv[4], "w"), delimiter="\t")
for r in csv.DictReader(open(sys.argv[3]), delimiter="\t"):
    if r["in_ehangor"] != "0" or r["in_qmd"] == "1" or r["dir"] in THIRD:
        continue
    if "venv/" in r["path"] or "/html" in r["path"] or int(r["size"]) > 3_000_000:
        continue
    try:
        text = open(r["path"], encoding="utf-8").read()
    except Exception:
        continue
    cands = []
    if r["path"].endswith(".py"):
        try:
            for node in ast.walk(ast.parse(text)):
                if isinstance(node, ast.Constant) and isinstance(node.value, str):
                    cands += [
                        x.strip()
                        for x in node.value.splitlines()
                        if len(x.strip()) >= 40
                    ]
        except SyntaxError:
            pass
    else:
        cands = [x.strip() for x in text.splitlines() if len(x.strip()) >= 40]
    cands = list(dict.fromkeys(cands))
    out.writerow(
        [
            r["path"],
            len(cands),
            sum(c in eh for c in cands),
            sum(c in qm for c in cands),
        ]
    )
