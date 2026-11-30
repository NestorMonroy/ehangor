"""Escribe la lista de miembros de las filas de grupo de ``inventory.tsv``.

Uso: python3 -I group_members.py INVENTORY.tsv SECOND_PASS.tsv ROWS.json OUT.tsv

- SECOND_PASS.tsv: salida de ``group_members_second_pass.py``.
- ROWS.json: salida de ``untracked_rows.py`` (filas nuevas de AP-09 y sus
  miembros); se suponen añadidas a INVENTORY.tsv a partir de la línea
  ``FIRST_NEW_LINE``.
- Filas de la primera pasada (directorio o patrón): listado actual de /tmp.

El SHA-256 se escribe solo para miembros no descartados; de los ``DISCARDED``,
ruta y tamaño.
"""

import csv
import glob
import hashlib
import json
import os
import sys

FIRST_NEW_LINE = 1196
DIRECTORY_ROWS = {
    323: "/tmp/obl142",
    364: "/tmp/ctx141/work-functional",
    375: "/tmp/audit141-scripts",
    414: "/tmp/exp141-playback",
    431: "/tmp/scripts141inf",
    461: "/tmp/exp142/inventory",
    462: "/tmp/ctx141/inv-scripts",
}
PATTERN_ROWS = {
    292: [
        "/tmp/ctx140/*.log",
        "/tmp/ctx141/*.log",
        "/tmp/ctx141/html-c/**",
        "/tmp/ctx140/ffmpeg-html/**",
    ],
    328: ["/tmp/exp142/obligations/*.diff"],
    331: [
        "/tmp/exp142/decisions/*.json",
        "/tmp/exp142/decisions/omnivoice-readme.md",
    ],
    332: ["/tmp/exp142/decisions/view-*.rst", "/tmp/exp142/decisions/*.diff"],
    423: ["/tmp/exp142/ogam-resources/gates-worktree*.log"],
    472: ["/tmp/exp142/retrieval/readme-*.md"],
}
HEADER = ["inventory_line", "group", "disposition", "path", "size", "sha256", "source"]


def sha256(path: str) -> str:
    """SHA-256 del contenido de un archivo."""
    with open(path, "rb") as handle:
        return hashlib.sha256(handle.read()).hexdigest()


def regular_files(base: str) -> list[str]:
    """Archivos regulares (sin enlaces) bajo un directorio, en orden estable."""
    found = []
    for root, dirs, files in os.walk(base):
        dirs.sort()
        for name in sorted(files):
            path = os.path.join(root, name)
            if os.path.isfile(path) and not os.path.islink(path):
                found.append(path)
    return found


def pattern_files(patterns: list[str]) -> list[str]:
    """Archivos regulares que casan con los patrones, sin repetir."""
    found: list[str] = []
    for pattern in patterns:
        for path in sorted(glob.glob(pattern, recursive=True)):
            regular = os.path.isfile(path) and not os.path.islink(path)
            if regular and path not in found:
                found.append(path)
    return found


class Writer:
    """Escribe miembros y cuenta por fuente."""

    def __init__(self, handle, inventory: list[list[str]]) -> None:
        """Prepara el escritor y el índice de orígenes con fila propia."""
        self.out = csv.writer(handle, delimiter="\t", lineterminator="\n")
        self.out.writerow(HEADER)
        self.inventory = inventory
        self.own: dict[str, int] = {}
        for line, row in enumerate(inventory[1:], start=2):
            for origin in row[2].split(", "):
                self.own.setdefault(origin.strip(), line)
        self.counts: dict[str, int] = {}

    def member(self, line: int, path: str, sha: str, size: str, source: str) -> None:
        """Escribe un miembro de la fila ``line``."""
        row = self.inventory[line - 1]
        self.out.writerow([line, row[1], row[6], path, size, sha, source])
        self.counts[source] = self.counts.get(source, 0) + 1

    def listed(self, line: int, path: str, note: str, skip_own: bool) -> None:
        """Escribe un miembro tomado del listado actual de /tmp."""
        size = str(os.path.getsize(path))
        own = self.own.get(path)
        if own is not None and (skip_own or own != line):
            self.member(own, path, "-", size, "listing-2026-11-30 (fila propia)")
            return
        row = self.inventory[line - 1]
        html = "/html" in path or path.endswith(".html")
        sha = "-" if row[6] == "DISCARDED" or html else sha256(path)
        self.member(line, path, sha, size, f"listing-2026-11-30 ({note})")


def main() -> int:
    """Escribe OUT.tsv y muestra los recuentos por fuente."""
    inventory_path, second_pass, rows_json, out_path = sys.argv[1:5]
    with open(inventory_path, encoding="utf-8") as handle:
        inventory = list(csv.reader(handle, delimiter="\t"))
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        writer = Writer(handle, inventory)
        with open(second_pass, encoding="utf-8") as source:
            for row in csv.DictReader(source, delimiter="\t"):
                kept = row["disposition"] in ("INTEGRATED", "SUPERSEDED")
                sha = row["sha256"] if kept else "-"
                line = int(row["inventory_line"])
                writer.member(line, row["path"], sha, row["size"], "classified-c093e1a")
        for line, base in DIRECTORY_ROWS.items():
            assert inventory[line - 1][2].startswith(base + " ("), line
            note = "asignación por directorio: inferencia"
            for path in regular_files(base):
                writer.listed(line, path, note, skip_own=True)
        for line, patterns in PATTERN_ROWS.items():
            for path in pattern_files(patterns):
                writer.listed(line, path, "patrón de la fila", skip_own=False)
        with open(rows_json, encoding="utf-8") as source:
            new = json.load(source)
        for index, files in new["members"]:
            line = FIRST_NEW_LINE + index
            expected = new["rows"][index]
            row = inventory[line - 1]
            assert row[1] == expected[1] and row[6] == expected[6], line
            for path in files:
                sha = "-" if row[6] == "DISCARDED" else sha256(path)
                size = str(os.path.getsize(path))
                writer.member(
                    line, path, sha, size, "listing-2026-11-30 (fila nueva, AP-09)"
                )
    print(writer.counts)
    return 0


if __name__ == "__main__":
    sys.exit(main())
