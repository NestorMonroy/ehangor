#!/usr/bin/env bash
# Sonda sintética discriminante de la integración consistente (I141-124b,
# instrucción 1.4.3, §91 y §201). Sobre un clon desechable crea, en una
# línea first-parent, tres pares de commits: un defecto de integración y su
# integración completa. Se espera FAIL en el primero de cada par y PASS en
# el segundo, con la columna del defecto como única diferencia:
#   1. documento nuevo sin fila de disposición ni entrada de índice
#      (toctree y disposición);  2. integración completa;
#   3. enlace :doc: a un documento renombrado (enlaces);  4. corregido;
#   5. carpeta de workspace sin manifest.json (workspace);  6. corregido.
# Sustituye a la sonda de commits sueltos 9c56e93 y 6790fb2, que no
# conserva ninguna referencia: esta se reconstruye siempre desde el guion.
#
# Uso: run-synthetic-probe.sh <clon-desechable> <commit-base> <python> <salida.tsv>
# No usar sobre un repositorio que no sea desechable: crea la rama
# probe/integration. Requiere identidad Git en el entorno.
set -eu
repo=$(cd "$1" && pwd); base=$2; py=$3; out=$4
here=$(cd "$(dirname "$0")" && pwd)
git -C "$repo" checkout -q -B probe/integration "$base"
cd "$repo"
commit() { git add -A doc .agents; git commit -q -m "$1" -m "Synthetic probe step."; }
regen() {
  "$py" -m tools.documentation.document_disposition \
    --data doc/engineering/document-disposition.csv \
    --output doc/engineering/document-disposition.rst >/dev/null
}
# 1-2: documento sin fila ni índice, después completo
doc=doc/knowledge-base/research/synthetic-probe.rst
printf '%s\n' '.. _knowledge-base-research-synthetic-probe:' '' '===============' \
  'Synthetic probe' '===============' '' 'Texto de la sonda.' > "$doc"
commit "Add an incompletely integrated probe"
printf '%s\n' 'knowledge-base/research/synthetic-probe.rst,Synthetic probe,Investigación,Prueba,PRESERVE,doc/knowledge-base/research/synthetic-probe.rst,NONE,Prueba discriminante,Ninguno,Ninguna' \
  >> doc/engineering/document-disposition.csv
"$py" - <<'PY'
from pathlib import Path
p = Path("doc/knowledge-base/index.rst")
s = p.read_text(encoding="utf-8")
anchor = "   research/speech-processing-analysis\n"
assert anchor in s
p.write_text(s.replace(anchor, anchor + "   research/synthetic-probe\n", 1), encoding="utf-8")
PY
regen; commit "Complete the probe integration"
# 3-4: enlace a un documento renombrado, después corregido
printf '\n%s\n' 'Véase :doc:`vocabulario </architecture/00-vocabulary>`.' >> "$doc"
regen; commit "Link the probe to a renamed document"
sed -i 's#/architecture/00-vocabulary#/architecture/design-vocabulary#' "$doc"
regen; commit "Repoint the probe link"
# 5-6: carpeta de workspace sin manifiesto, después declarada
mkdir -p .agents/workspace/synthetic-probe
printf '%s\n' '# synthetic-probe' '' 'Carpeta de la sonda.' > .agents/workspace/synthetic-probe/README.md
regen; commit "Add a probe workspace folder without manifest"
c5=$(git rev-parse --short=7 HEAD)
"$py" - "$c5" <<'PY'
import json, sys
from pathlib import Path
m = {
    "activity": "synthetic-probe",
    "objective": "Synthetic probe folder",
    "provenance": {"instruction": "1.4.3"},
    "reproduction": [],
    "limitations": ["Synthetic"],
    "target_authorities": ["doc/project-management/agent-coordination.rst"],
    "integration": {"state": "INTEGRATED", "commit": sys.argv[1]},
    "disposition": "DISCARDED",
    "artifacts": [],
}
Path(".agents/workspace/synthetic-probe/manifest.json").write_text(
    json.dumps(m, indent=2) + "\n", encoding="utf-8")
PY
regen; commit "Declare the probe workspace manifest"
set +e
PYTHON="$py" bash "$here/check-integration-line.sh" "$repo" "$base..probe/integration" "$out"
echo "check-integration-line exit=$?" >&2
exit 0
