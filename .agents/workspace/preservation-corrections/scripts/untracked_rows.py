"""Genera las filas de inventario de elementos de /tmp sin fila (AP-09).

Uso: python3 -I untracked_rows.py OUT.json

OUT.json: ``{"rows": [...], "members": [[índice de fila, [rutas]], ...]}``.
Las filas tienen las nueve columnas de ``inventory.tsv``; las de grupo llevan
recuento y bytes en «verificación».
"""

import hashlib
import json
import os
import sys

NOTE = " (preservation-corrections, AP-09)"
RT = "/tmp/recovery-tools"
KW = "/tmp/kr2-work"
TARGET = "/tmp/exp142/experiments/m2v-harness/target"
TARGET_BINARY = TARGET + "/release/m2v-batch-order-harness"
FIRST_PASS = [
    "build.py",
    "classify_tmp.py",
    "compare_fts.py",
    "contained.py",
    "ids_integrated.py",
    "meta.py",
    "registered.py",
    "verify_preserved.py",
    "tmpdirs.tsv",
    "registered.tsv",
    "plan.tsv",
    "not_preserved.tsv",
    "ident.json",
    "verif.json",
    "reg-hashes",
    "ruff-tmp.toml",
]
SECOND_PASS = [
    "build_inventory.py",
    "materialize.py",
    "update_activities.py",
    "peek.sh",
]
DRAFTS = [
    "build_corpus.py",
    "classify.py",
    "contained.py",
    "contained_fast.py",
    "scan.py",
    "anchor_labels.py",
]
CORPUS_PREFIXES = (
    "corpus-",
    "ehangor-blobs",
    "qmd-blobs",
    "head-blobs",
    "ws-sha",
    "blob-origin",
    "eh-subjects",
    "qmd-subjects",
)
INTERMEDIATE = [
    "classified.tsv",
    "classified2.tsv",
    "classified-own.tsv",
    "c-own.tsv",
    "c-disc.tsv",
    "scan.tsv",
    "scan-t.tsv",
    "contained.tsv",
    "contained2.tsv",
    "new-files.txt",
    "preserved.json",
    "before-counts.txt",
    "il-full.json",
    "il-map.csv",
    "fts-regen.json",
    "mux-baseline-run.json",
    "mux-baseline-run.err",
    "mux-extended-run.json",
    "mux-extended-run.err",
]
FIRST_PASS_OTHER = [
    "cand-hashes",
    "candidates.sha",
    "gates-1.log",
    "gates-final.log",
    "gates-final2.log",
    "view-with.rst",
    "inventory.tsv",
]
WS = ".agents/workspace/"


def walk(base: str, keep=None) -> list[str]:
    """Archivos regulares bajo ``base`` que cumplen ``keep``, en orden estable."""
    found = []
    for root, dirs, files in os.walk(base):
        dirs.sort()
        for name in sorted(files):
            path = os.path.join(root, name)
            regular = os.path.isfile(path) and not os.path.islink(path)
            if regular and (keep is None or keep(path)):
                found.append(path)
    return found


def sha256(path: str) -> str:
    """SHA-256 del contenido de un archivo."""
    with open(path, "rb") as handle:
        return hashlib.sha256(handle.read()).hexdigest()


class Rows:
    """Acumula filas sueltas y de grupo."""

    def __init__(self) -> None:
        """Empieza sin filas."""
        self.rows: list[list[str]] = []
        self.members: list[list] = []

    def single(self, act: str, ident: str, origin: str, dest: str, why: str) -> None:
        """Fila de un artefacto conservado."""
        verification = "NO_REGISTERED_HASH; Inspeccionado"
        disposition = "PRESERVED_AS_EVIDENCE"
        digest = sha256(origin)
        row = [act, ident, origin, digest, "-", verification, disposition]
        self.rows.append([*row, dest, why + NOTE])

    def group(self, act: str, label: str, base: str, files: list[str], how) -> None:
        """Fila de grupo; ``how`` = (disposición, destino, justificación, nivel)."""
        disposition, dest, why, level = how
        count = len(files)
        size = sum(os.path.getsize(path) for path in files)
        sample = ", ".join(path[len(base) + 1 :] for path in files[:3])
        more = ", …" if count > 3 else ""
        self.rows.append(
            [
                act,
                f"{label}: {count} archivos",
                f"{base} ({sample}{more})",
                "-",
                "-",
                f"{level} ({count} archivos, {size} bytes)",
                disposition,
                dest,
                why + NOTE,
            ]
        )
        self.members.append([len(self.rows) - 1, files])


def recovery_rows(out: Rows) -> None:
    """Filas de /tmp/recovery-tools y /tmp/kr2-work."""
    inv = "recovery-inventory"
    for name in FIRST_PASS:
        dest = f"{WS}{inv}/scripts/first-pass/{name}"
        why = (
            "Guion, entrada o salida intermedia de la primera pasada; "
            "copia ejecutada sin reformatear"
        )
        out.single(inv, name, f"{RT}/{name}", dest, why)
    out.group(
        inv,
        "recovery-tools",
        RT,
        walk(f"{RT}/repro"),
        (
            "DISCARDED",
            "verification.json",
            "Salidas de las reproducciones de la primera pasada (JSON y medios "
            "sintéticos); su resultado está en verification.json y se regeneran "
            "con los guiones de cada actividad",
            "Inspeccionado",
        ),
    )
    out.group(
        inv,
        "recovery-tools",
        RT,
        walk(f"{RT}/disc"),
        (
            "DISCARDED",
            "-",
            "Copia del repositorio para la prueba discriminante de "
            "verify_preserved.py: 498/501 blobs Git; los 3 restantes son "
            "mutantes de una línea (sha256 a ceros, comentario añadido)",
            "Ejecutado",
        ),
    )
    out.group(
        inv,
        "recovery-tools",
        RT,
        walk(f"{RT}/rows"),
        (
            "SUPERSEDED",
            f"{WS}{inv}/inventory.tsv",
            "Filas intermedias por actividad que build.py volcó en el "
            "inventario de la primera pasada (478bb1d)",
            "Inspeccionado",
        ),
    )
    out.group(
        inv,
        "recovery-tools",
        RT,
        [f"{RT}/{name}" for name in FIRST_PASS_OTHER] + walk(f"{RT}/__pycache__"),
        (
            "DISCARDED",
            "-",
            "Listas de hashes de candidatos de /tmp (regenerables mientras "
            "exista), salidas de gates, vista generada, caché de Python e "
            "inventory.tsv de la primera pasada (blob de 478bb1d)",
            "Inspeccionado",
        ),
    )
    for name in SECOND_PASS:
        dest = f"{WS}{inv}/scripts/second-pass/{name}"
        why = "Guion ejecutado de la segunda pasada; copia sin reformatear"
        out.single(inv, name, f"{KW}/{name}", dest, why)
    out.group(
        inv,
        "kr2-work",
        KW,
        [f"{KW}/{name}" for name in DRAFTS] + walk(f"{KW}/final"),
        (
            "SUPERSEDED",
            f"{WS}{inv}/scripts",
            "Borradores y copias finales de los guiones de la segunda pasada: "
            "final/ idéntico (SHA-256) a c093e1a; classify.py y build_corpus.py "
            "difieren en 2 y 1 líneas sin espacios de los conservados; "
            "anchor_labels.py idéntico a "
            "documentation-root-migration/scripts/anchor_labels.py",
            "Inspeccionado",
        ),
    )
    out.group(
        inv,
        "kr2-work",
        KW,
        walk(f"{KW}/il"),
        (
            "DISCARDED",
            "-",
            "Copia del repositorio para regenerar internal-links: 516/521 blobs "
            "Git; los 5 restantes son caché de Python",
            "Ejecutado",
        ),
    )
    corpus = [
        f"{KW}/{name}"
        for name in sorted(os.listdir(KW))
        if os.path.isfile(f"{KW}/{name}") and name.startswith(CORPUS_PREFIXES)
    ]
    out.group(
        inv,
        "kr2-work",
        KW,
        corpus,
        (
            "DISCARDED",
            "scripts/build_corpus.py",
            "Corpus y listas de blobs de las historias de ehangor y del "
            "predecesor; regenerables desde Git con build_corpus.py",
            "Inspeccionado",
        ),
    )
    out.group(
        inv,
        "kr2-work",
        KW,
        [f"{KW}/{name}" for name in INTERMEDIATE],
        (
            "SUPERSEDED",
            f"{WS}{inv}/second-pass-classification.tsv",
            "Datos intermedios de la segunda pasada; su resultado está en "
            "second-pass-classification.tsv, inventory.tsv y group-members.tsv.gz "
            "(miembros de grupo derivados de classified2.tsv)",
            "Inspeccionado",
        ),
    )


def other_rows(out: Rows) -> None:
    """Filas de sh-png, sh-proto-test y el directorio target de m2v."""
    act = "stakeholder-reconciliation"
    out.group(
        act,
        "sh-png",
        "/tmp/sh-png",
        walk("/tmp/sh-png", lambda path: path.endswith(".puml")),
        (
            "INTEGRATED",
            "historia Git (blobs)",
            "Blob idéntico presente en la historia (d0f032b, "
            "stakeholder-reconciliation/prototypes)",
            "Ejecutado",
        ),
    )
    out.group(
        act,
        "sh-png",
        "/tmp/sh-png",
        walk("/tmp/sh-png", lambda path: path.endswith(".png")),
        (
            "DISCARDED",
            "-",
            "Renderizados PNG de los .puml versionados; reconstruibles",
            "Inspeccionado",
        ),
    )
    out.group(
        act,
        "sh-proto-test",
        "/tmp/sh-proto-test",
        walk("/tmp/sh-proto-test"),
        (
            "DISCARDED",
            "-",
            "Pruebas de sintaxis de PlantUML Salt (3–20 líneas, «title "  # noqa: RUF001
            "Prueba») y sus renderizados; sin valor de reproducción propio; "
            "ningún .puml es blob Git",
            "Inspeccionado",
        ),
    )
    out.group(
        "model2vec-batch-order",
        "m2v-harness-target",
        TARGET,
        walk(TARGET, lambda path: path != TARGET_BINARY),
        (
            "DISCARDED",
            "-",
            "Directorio de compilación de cargo del arnés conservado "
            "(src/main.rs, Cargo.toml, Cargo.lock); el binario tiene fila "
            "propia; reconstruible",
            "Inspeccionado",
        ),
    )


def main() -> int:
    """Escribe OUT.json con las filas y los miembros de cada grupo."""
    out = Rows()
    out.single(
        "reference-inventory",
        "clone-playback.log",
        "/tmp/ref141/clone-playback.log",
        f"{WS}reference-inventory/results/clone-playback.log",
        "Órdenes de clonado de seis referencias de reproducción con sus "
        "conjuntos sparse; registra tres intentos fallidos de sparse-checkout "
        "(el estado final de los clones difiere)",
    )
    recovery_rows(out)
    other_rows(out)
    with open(sys.argv[1], "w", encoding="utf-8") as handle:
        json.dump(
            {"rows": out.rows, "members": out.members}, handle, ensure_ascii=False
        )
    total = sum(len(files) for _, files in out.members)
    print(len(out.rows), total)
    return 0


if __name__ == "__main__":
    sys.exit(main())
