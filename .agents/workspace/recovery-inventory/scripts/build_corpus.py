"""Vuelca el texto de todos los blobs de una lista (corpus para la contención). Uso: build_corpus.py REPO BLOBS OUT"""

# Guion de la segunda pasada de recuperación (c093e1a), conservado tal como
# se ejecutó: sus entradas de /tmp ya no existen y no puede reejecutarse.
# workspace-integrity solo lo formateó con AST idéntico; corregir estas
# reglas cambiaría el AST (§19.6 de la coordinación de agentes).
# ruff: noqa: D415, E401, E501, E741, I001, SIM115

import subprocess, sys

repo, blobs, out = sys.argv[1:4]
ids = [l.split()[0] for l in open(blobs) if l.strip()]
open(out + ".ids", "w").write("\n".join(ids) + "\n")
p = subprocess.Popen(
    ["git", "-C", repo, "cat-file", "--batch"],
    stdin=open(out + ".ids"),
    stdout=subprocess.PIPE,
)
with open(out, "wb") as f:
    for _ in ids:
        hdr = p.stdout.readline().split()
        if len(hdr) < 3:
            continue
        n = int(hdr[2])
        data = p.stdout.read(n)
        p.stdout.read(1)
        if b"\0" not in data[:8000]:
            f.write(data)
            f.write(b"\n\0\n")
