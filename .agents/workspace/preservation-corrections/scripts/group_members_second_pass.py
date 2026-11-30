"""Reconstruye los miembros de las filas de grupo de la segunda pasada.

Uso: python3 -I group_members_second_pass.py INVENTORY.tsv CLASSIFIED.tsv OUT.tsv

Agrupa CLASSIFIED.tsv (``/tmp/kr2-work/classified2.tsv``) con la misma clave
que ``recovery-inventory/scripts/second-pass/build_inventory.py`` (directorio,
disposición, destino o «historia Git (blobs)», justificación) y asigna cada
grupo a la fila ``<dir>: <n> archivos`` de INVENTORY.tsv con esa clave y ese
recuento; si la justificación cambió después, por directorio, disposición,
destino y recuento cuando el grupo es único. Informa las filas sin grupo
(``UNMATCHED``).
"""

import csv
import re
import sys
from collections import OrderedDict

SKIPPED_PATH = "/tmp/obl130/rows130.py"
KEPT = ("PRESERVED_AS_EVIDENCE", "PENDING_INTEGRATION")
GROUP_IDENTITY = re.compile(r"^(.+): (\d+) archivos$")


def read_groups(classified_path: str) -> OrderedDict:
    """Agrupa las filas clasificadas no conservadas por su clave de grupo."""
    groups: OrderedDict = OrderedDict()
    with open(classified_path, encoding="utf-8") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            if row["path"] == SKIPPED_PATH or row["disposition"] in KEPT:
                continue
            blobish = row["evidence"].startswith("Ejecutado (blob")
            destination = "historia Git (blobs)" if blobish else row["destination"]
            key = (row["dir"], row["disposition"], destination, row["justification"])
            groups.setdefault(key, []).append(row)
    return groups


def by_prefix(groups: OrderedDict, prefix: tuple, count: int) -> list | None:
    """Grupo único con ese directorio, disposición, destino y recuento, o ``None``.

    Cubre filas cuya justificación se corrigió después de ``c093e1a`` (p. ej.
    la 1175, AP-07): la clave completa ya no coincide con la clasificación.
    """
    found = [
        members
        for key, members in groups.items()
        if key[:3] == prefix and len(members) == count
    ]
    return found[0] if len(found) == 1 else None


def main() -> int:
    """Escribe OUT.tsv con una línea por miembro de cada fila de grupo."""
    inventory_path, classified_path, out_path = sys.argv[1:4]
    csv.field_size_limit(10**8)
    groups = read_groups(classified_path)
    with open(inventory_path, encoding="utf-8") as handle:
        rows = list(csv.reader(handle, delimiter="\t"))
    by_line = {}
    for line, row in enumerate(rows[1:], start=2):
        match = GROUP_IDENTITY.match(row[1])
        if not match or not row[2].startswith("/tmp/"):
            continue
        members = groups.get((match.group(1), row[6], row[7], row[8]))
        if members is None:
            prefix = (match.group(1), row[6], row[7])
            members = by_prefix(groups, prefix, int(match.group(2)))
        if members is None or len(members) != int(match.group(2)):
            found = None if members is None else len(members)
            print("UNMATCHED", line, match.group(1), row[6], match.group(2), found)
            continue
        by_line[line] = (row[1], members)
    total = sum(len(members) for _, members in by_line.values())
    print("group_rows", len(by_line), "members", total)
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(
            ["inventory_line", "group", "path", "size", "sha256", "disposition"]
        )
        for line, (identity, members) in by_line.items():
            for row in members:
                writer.writerow(
                    [
                        line,
                        identity,
                        row["path"],
                        row["size"],
                        row["sha256"],
                        row["disposition"],
                    ]
                )
    return 0


if __name__ == "__main__":
    sys.exit(main())
