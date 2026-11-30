"""Compara una nueva ejecución de ``run.sh`` de multilingual-muxing con lo publicado.

Argumentos: JSON de evidencia publicado
(``doc/quality/experiments/multilingual-muxing-experiment.json``), registro de
la nueva ejecución y registro conservado
(``results/extended-run/experiment.log``). Compara los SHA-256 de entradas y
salidas y los hashes de paquetes con los del JSON publicado y clasifica cada
línea distinta entre los dos registros: tiempos medidos, inodos, rutas
absolutas, hashes de contenedores MKV y resto. Escribe un JSON en la salida
estándar.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

SHA_LINE = re.compile(r"^([0-9a-f]{64})  (\S+)$")
PACKET_LINE = re.compile(r"^(\S+) ([av]:\d+) ([0-9a-f]{64})$")
PACKET_SOURCES = {"original": "original.mp4", "dub-es": "dub-es.m4a"}


def parse(log: str) -> tuple[dict[str, str], dict[str, str]]:
    """Devuelve los SHA-256 de archivos y los hashes de paquetes del registro."""
    files: dict[str, str] = {}
    packets: dict[str, str] = {}
    for line in log.splitlines():
        if m := SHA_LINE.match(line):
            files[m.group(2)] = m.group(1)
        elif m := PACKET_LINE.match(line):
            name = PACKET_SOURCES.get(m.group(1), m.group(1))
            packets[f"{name} {m.group(2)}"] = m.group(3)
    return files, packets


def classify(old: str, new: str) -> str:
    """Clasifica una pareja de líneas distintas de los dos registros."""
    if "_seconds=" in old and "_seconds=" in new:
        return "measured_time"
    if "inode=" in old and "inode=" in new:
        return "inode_and_mkv_prefix"
    if "files_to_delete=" in old:
        return "absolute_path"
    if (m := SHA_LINE.match(old)) and m.group(2).endswith(".mkv"):
        return "mkv_container_hash"
    return "other"


def compare(expected: dict[str, str], found: dict[str, str]) -> dict[str, object]:
    """Compara dos mapas nombre → hash."""
    equal = sorted(k for k in expected if found.get(k) == expected[k])
    differ = sorted(k for k in expected if k in found and found[k] != expected[k])
    missing = sorted(k for k in expected if k not in found)
    return {
        "total": len(expected),
        "equal": equal,
        "differ": differ,
        "missing": missing,
    }


def main() -> int:
    """Escribe el informe de comparación."""
    published = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    new_log = Path(sys.argv[2]).read_text(encoding="utf-8")
    old_log = Path(sys.argv[3]).read_text(encoding="utf-8")
    new_files, new_packets = parse(new_log)
    old_lines, new_lines = old_log.splitlines(), new_log.splitlines()
    differences: dict[str, int] = {}
    if len(old_lines) == len(new_lines):
        for old, new in zip(old_lines, new_lines, strict=True):
            if old != new:
                kind = classify(old, new)
                differences[kind] = differences.get(kind, 0) + 1
    report = {
        "log_lines": {"preserved": len(old_lines), "new": len(new_lines)},
        "inputs_sha256": compare(published["inputs_sha256"], new_files),
        "outputs_sha256": compare(published["outputs_sha256"], new_files),
        "input_packet_sha256": compare(published["input_packet_sha256"], new_packets),
        "log_line_differences": differences,
    }
    json.dump(report, sys.stdout, ensure_ascii=False, indent=1)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
