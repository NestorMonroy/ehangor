"""Población de enlaces internos y anclas, y etiquetas RST propuestas.

Uso, desde la raíz del repositorio:

    uv run python /tmp/ev130/inventory-tools/anchor_labels.py \
        --root docs/source --json SALIDA.json --csv SALIDA.csv

Reutiliza los lectores del repositorio (`tools/documentation/source_documents`,
`markdown_reader`) y la convención de anclas (`tools/documentation/anchors`).
Etiquetas: esquema de `/tmp/ev130/label-scheme.md`. Termina con 0 si no hay
colisiones de etiqueta ni enlaces internos sin resolver, 1 si los hay.
"""

import argparse
import csv
import json
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path, PurePosixPath

sys.path.insert(0, str(Path.cwd()))

from tools.documentation.anchors import CODE_BLOCK, HEADING, github_anchor  # noqa: E402
from tools.documentation.layout import THIRD_PARTY_MATERIAL  # noqa: E402
from tools.documentation.source_documents import all_documents, read_document  # noqa: E402

CATALOG_PREFIXES = ("uc-", "adr-", "br-", "breq-", "fr-", "sup-", "d-", "r-", "dn-")


def ascii_slug(text: str) -> str:
    """Minúsculas ASCII, letras, cifras y guiones simples."""
    folded = unicodedata.normalize("NFKD", text)
    folded = "".join(c for c in folded if not unicodedata.combining(c)).lower()
    out = []
    for character in folded:
        out.append(character if character.isascii() and character.isalnum() else "-")
    slug = "".join(out)
    while "--" in slug:
        slug = slug.replace("--", "-")
    return slug.strip("-")


def document_label(relative: str) -> str:
    """Etiqueta de documento: ruta sin extensión, `/` → `-` (estándar RST §5)."""
    return ascii_slug(str(PurePosixPath(relative).with_suffix("")).replace("/", "-"))


def heading_anchors(text: str) -> list[tuple[str, str, int]]:
    """(encabezado, ancla, nivel) en orden, con el sufijo de los repetidos."""
    seen: Counter[str] = Counter()
    result = []
    stripped = CODE_BLOCK.sub(lambda m: "\n" * m.group(0).count("\n"), text)
    for line in stripped.splitlines():
        match = HEADING.match(line)
        if not match:
            continue
        heading = match.group(1)
        level = len(line) - len(line.lstrip("#"))
        anchor = github_anchor(heading)
        final = anchor if not seen[anchor] else f"{anchor}-{seen[anchor]}"
        seen[anchor] += 1
        result.append((heading, final, level))
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default="docs/source")
    parser.add_argument("--json", type=Path, required=True)
    parser.add_argument("--csv", type=Path, required=True)
    arguments = parser.parse_args()
    repository = Path.cwd().resolve()
    base = (repository / arguments.root).resolve()
    third = (base / THIRD_PARTY_MATERIAL).resolve()
    documents = [*all_documents(base), repository / "README.md"]
    third_party_md = sorted((repository / "third_party").rglob("*.md"))
    documents += third_party_md

    def rel(path: Path) -> str:
        return path.resolve().relative_to(repository).as_posix()

    def in_root(path: Path) -> bool:
        return path.resolve().is_relative_to(base)

    anchors_by_doc: dict[str, list[tuple[str, str, int]]] = {}
    for path in all_documents(base):
        anchors_by_doc[rel(path)] = heading_anchors(path.read_text("utf-8"))

    links = []
    kinds: Counter[str] = Counter()
    broken = []
    for path in documents:
        structure = read_document(path)
        source = rel(path)
        source_class = (
            "third-party"
            if path.resolve().is_relative_to(third)
            else ("own" if in_root(path) else "outside-root")
        )
        for reference in structure.references:
            if reference.kind != "path":
                continue
            target, _, fragment = reference.target.partition("#")
            destination = (path.parent / target).resolve() if target else path.resolve()
            exists = destination.exists()
            dest_rel = (
                destination.relative_to(repository).as_posix()
                if destination.is_relative_to(repository)
                else str(destination)
            )
            if not exists:
                kind = "missing"
            elif not target:
                kind = "same-document-anchor"
            elif destination.is_dir():
                kind = "directory"
            elif destination.suffix in (".md", ".rst") and in_root(destination):
                kind = "document-anchor" if fragment else "document"
            elif in_root(destination):
                kind = "root-file"
            else:
                kind = "outside-root"
            kinds[kind] += 1
            record = {
                "source": source,
                "source_class": source_class,
                "line": reference.line,
                "target": reference.target,
                "resolved": dest_rel,
                "fragment": fragment,
                "kind": kind,
            }
            if fragment and kind in ("same-document-anchor", "document-anchor"):
                names = {a for _, a, _ in anchors_by_doc.get(dest_rel, [])}
                record["anchor_exists"] = fragment in names
                if fragment not in names and source_class == "own":
                    broken.append(record)
            links.append(record)

    referenced: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for record in links:
        if record["fragment"] and record["kind"] in (
            "same-document-anchor",
            "document-anchor",
        ):
            referenced[(record["resolved"], record["fragment"])].append(record)

    conversion = {}
    disposition_csv = base / "engineering/document-disposition.csv"
    if disposition_csv.is_file():
        with disposition_csv.open(encoding="utf-8", newline="") as handle:
            for row in csv.DictReader(handle):
                if "conversion" in row:
                    conversion[row["path"]] = row["conversion"] == "CONVERT"

    def converted(relative: str, third_party_doc: bool) -> str:
        if relative in conversion:
            return "yes" if conversion[relative] else "no"
        return "no" if third_party_doc else "yes"

    root_prefix = rel(base) + "/"
    rows = []
    labels: Counter[str] = Counter()
    for document in sorted(anchors_by_doc):
        relative = document.removeprefix(root_prefix)
        third_party_doc = (repository / document).resolve().is_relative_to(third)
        label = document_label(relative)
        labels[label] += 1
        rows.append(
            {
                "document": relative,
                "heading": "",
                "level": 0,
                "markdown_anchor": "",
                "rst_label": label,
                "label_kind": "document",
                "incoming": sum(
                    1
                    for r in links
                    if r["resolved"] == document
                    and r["kind"] in ("document", "document-anchor")
                ),
                "converted": converted(relative, third_party_doc),
            }
        )
        for heading, anchor, level in anchors_by_doc[document]:
            incoming = referenced.get((document, anchor), [])
            if not incoming:
                continue
            section = f"{label}-{ascii_slug(anchor)}"
            labels[section] += 1
            rows.append(
                {
                    "document": relative,
                    "heading": heading,
                    "level": level,
                    "markdown_anchor": anchor,
                    "rst_label": section,
                    "label_kind": "section",
                    "incoming": len(incoming),
                    "converted": converted(relative, third_party_doc),
                }
            )
    collisions = {k: v for k, v in labels.items() if v > 1}
    catalog_shaped = [
        k
        for k in labels
        if any(k.startswith(p) for p in CATALOG_PREFIXES)
        and k.split("-", 1)[1].replace("-", "").isdigit()
    ]
    all_anchors = sum(len(v) for v in anchors_by_doc.values())
    own_docs = [d for d in anchors_by_doc if not (repository / d).resolve().is_relative_to(third)]
    summary = {
        "documents": len(anchors_by_doc),
        "own_documents": len(own_docs),
        "third_party_documents": len(anchors_by_doc) - len(own_docs),
        "linking_documents": len(documents),
        "headings_total": all_anchors,
        "path_links_total": len(links),
        "path_links_by_kind": dict(sorted(kinds.items())),
        "path_links_by_source_class": dict(
            sorted(Counter(r["source_class"] for r in links).items())
        ),
        "links_with_fragment": sum(1 for r in links if r["fragment"]),
        "referenced_anchors": len(referenced),
        "referenced_anchors_in_third_party": sum(
            1 for (d, _) in referenced if (repository / d).resolve().is_relative_to(third)
        ),
        "document_labels": sum(1 for r in rows if r["label_kind"] == "document"),
        "section_labels": sum(1 for r in rows if r["label_kind"] == "section"),
        "label_collisions": len(collisions),
        "converted_documents": sum(1 for r in rows if r["label_kind"] == "document" and r["converted"] == "yes"),
        "section_labels_in_unconverted_documents": sum(1 for r in rows if r["label_kind"] == "section" and r["converted"] == "no"),
        "catalog_shaped_labels": catalog_shaped,
        "own_broken_anchor_links": len(broken),
        "missing_targets_own": sum(
            1 for r in links if r["kind"] == "missing" and r["source_class"] == "own"
        ),
    }
    arguments.json.write_text(
        json.dumps(
            {
                "summary": summary,
                "collisions": collisions,
                "labels": rows,
                "links": links,
            },
            ensure_ascii=False,
            indent=1,
        )
        + "\n",
        "utf-8",
    )
    with arguments.csv.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(json.dumps(summary, ensure_ascii=False, indent=1))
    return 1 if collisions or broken else 0


if __name__ == "__main__":
    sys.exit(main())
