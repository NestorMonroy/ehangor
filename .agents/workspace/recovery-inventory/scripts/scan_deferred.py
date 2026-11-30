"""Escanea directorios de /tmp archivo por archivo (segunda pasada de recuperación).

Para cada archivo escribe SHA-256, identificador de blob Git y si ese blob está
en la historia de ehangor o del predecesor. Los directorios de entornos y
cachés se registran sin recorrerlos.

Uso: python3 -I scan_deferred.py EHANGOR_BLOBS PREDECESSOR_BLOBS OUT.tsv DIR...
(los archivos de blobs: un identificador por línea, de
``git rev-list --all --objects`` filtrado a blobs).
"""

# Guion de la segunda pasada de recuperación (c093e1a), conservado tal como
# se ejecutó: sus entradas de /tmp ya no existen y no puede reejecutarse.
# workspace-integrity solo lo formateó con AST idéntico; corregir estas
# reglas cambiaría el AST (§19.6 de la coordinación de agentes).
# ruff: noqa: E501, SIM115

import hashlib
import os
import sys

SKIP = {
    ".git",
    ".venv",
    "__pycache__",
    "node_modules",
    ".mypy_cache",
    ".ruff_cache",
    ".pytest_cache",
}
ehangor = set(open(sys.argv[1]).read().split())
predecessor = set(open(sys.argv[2]).read().split())
out = open(sys.argv[3], "w")
out.write("dir\tpath\tsize\tsha256\tblob\tin_ehangor\tin_qmd\n")
for name in sys.argv[4:]:
    for root, dirs, files in os.walk("/tmp/" + name):
        skipped = [x for x in dirs if x in SKIP]
        dirs[:] = [x for x in dirs if x not in SKIP]
        for s in skipped:
            out.write(f"{name}\t{os.path.join(root, s)}/\t-\t-\t-\tSKIPDIR\t-\n")
        for f in files:
            path = os.path.join(root, f)
            if os.path.islink(path) or not os.path.isfile(path):
                continue
            data = open(path, "rb").read()
            sha = hashlib.sha256(data).hexdigest()
            blob = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
            out.write(
                f"{name}\t{path}\t{len(data)}\t{sha}\t{blob}\t{int(blob in ehangor)}\t{int(blob in predecessor)}\n"
            )
