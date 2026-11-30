"""Controles de anulación: anula un control, cuenta fallos, restaura (git checkout)."""
import re, subprocess, sys, os
WT = sys.argv[1]
os.chdir(WT)
env = os.environ | {"UV_PROJECT_ENVIRONMENT": "/tmp/venv130-rsttools"}
CASES = [
 ("N1 filas con celdas de más", "tools/documentation/convert_markdown.py",
  "        assert node.map is not None\n        lines = self.source.text", "        return\n        lines = self.source.text", "tests/tools/documentation/test_convert_markdown.py"),
 ("N2 etiqueta de encabezado citado", "tools/documentation/convert_markdown.py",
  "        if (self.source.docname, anchor) in self.root.cited:", "        if False:", "tests/tools/documentation/test_convert_markdown.py"),
 ("N3 reescritura de enlaces en lotes", "tools/documentation/convert_markdown.py",
  "    _relink_lines(lines, _replacements(root, source))\n", "", "tests/tools/documentation/test_convert_markdown.py"),
 ("N4 guarda de comienzo de bloque", "tools/documentation/convert_markdown.py",
  "    if BLOCK_START.match(text):", "    if False:", "tests/tools/documentation/test_convert_markdown.py"),
 ("N5 comparación de bloques", "tools/documentation/compare_conversion.py",
  "    if before.blocks != after.blocks:", "    if False:", "tests/tools/documentation/test_compare_conversion.py"),
 ("N6 comparación de lectores", "tools/documentation/compare_conversion.py",
  "            for item in item_differences(first[key], second[key])", "            for item in []", "tests/tools/documentation/test_compare_conversion.py"),
 ("N7 rechazo de nodos desconocidos", "tools/documentation/compare_conversion.py",
  "            name = type(node).__name__\n            raise ComparisonError(", "            return\n            raise ComparisonError(", "tests/tools/documentation/test_compare_conversion.py"),
 ("N8 aceptaciones obsoletas", "tools/documentation/compare_conversion.py",
  "if d.split(\": \", 1)[0] in converted", "if False", "tests/tools/documentation/test_compare_conversion.py"),
 ("N9 :download: sin archivo", "tools/documentation/check_links.py",
  "    return None if path.is_file() else f\"missing file {target}\"", "    return None", "tests/tools/documentation/test_check_links.py"),
 ("N10 clase de referencia desconocida", "tools/documentation/check_links.py",
  "        return f\"unchecked reference kind {kind}: {target}\"", "        return None", "tests/tools/documentation/test_check_links.py"),
 ("N11 etiquetas (x)= de MyST", "tools/documentation/markdown_reader.py",
  "        match = LABEL.match(line)\n", "        match = None\n", "tests/tools/documentation/test_document_readers.py tests/tools/documentation/test_check_links.py"),
 ("N12 R1", "tools/documentation/rst_standard.py", "        *_r1(document, lines),\n", "", "tests/tools/documentation/test_rst_standard.py"),
 ("N13 R2", "tools/documentation/rst_standard.py", "        *_r2(document, lines, literal),\n", "", "tests/tools/documentation/test_rst_standard.py"),
 ("N14 R3", "tools/documentation/rst_standard.py", "        *_r3(document, lines),\n", "", "tests/tools/documentation/test_rst_standard.py"),
 ("N15 R6", "tools/documentation/rst_standard.py", "        *_r6(document, lines, literal),\n", "", "tests/tools/documentation/test_rst_standard.py"),
 ("N16 R15", "tools/documentation/rst_standard.py", "        *_r15(lines, literal),\n", "", "tests/tools/documentation/test_rst_standard.py"),
 ("N17 primer párrafo del campo RST", "tools/documentation/rst_reader.py",
  "                name.astext().strip(), first_paragraph(body)", "                name.astext().strip(), cell_inline(body)", "tests/tools/documentation/test_document_readers.py"),
]
def run(tests):
    r = subprocess.run(["uv","run","-q","pytest","-q","-p","no:cacheprovider",*tests.split()], capture_output=True, text=True, env=env)
    m = re.search(r"(\d+) failed", r.stdout); p = re.search(r"(\d+) passed", r.stdout)
    return int(m.group(1)) if m else 0, int(p.group(1)) if p else 0
rows=[]
for name, path, old, new, tests in CASES:
    text = open(path).read()
    assert text.count(old) == 1, (name, text.count(old))
    before = run(tests)
    open(path, "w").write(text.replace(old, new))
    try:
        nullified = run(tests)
    finally:
        subprocess.run(["git","checkout","--",path], check=True)
    after = run(tests)
    rows.append((name, path.split('/')[-1], before, nullified, after))
    print(f"{name}: antes {before[0]} fallos/{before[1]} ok; anulado {nullified[0]} fallos; restaurado {after[0]} fallos/{after[1]} ok", flush=True)
