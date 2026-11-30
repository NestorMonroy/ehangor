#!/usr/bin/env bash
# Reconstruye la sonda sintética de integration-consistency y la comprueba con
# su instrumento conservado. El procedimiento que creó los commits 9c56e93 y
# 6790fb2 no se conservó; aquí se reconstruye desde su contenido (git show):
#   1. documento nuevo sin fila de disposición ni entrada de índice;
#   2. fila, entrada de índice y vista regenerada en el mismo commit.
# Uso: reconstruct-synthetic-probe.sh <clon-desechable> <commit-base> <python> <salida.tsv>
# Crea una rama desechable `probe/reconstruction` en el clon indicado: no usar
# sobre un repositorio que no sea desechable. Requiere identidad Git en el
# entorno (GIT_AUTHOR_* y GIT_COMMITTER_*).
set -eu
repo=$(cd "$1" && pwd); base=$2; py=$3; out=$4
parent=$(mktemp -d)
tree=$parent/probe
git -C "$repo" worktree add -q -b probe/reconstruction "$tree" "$base"
cd "$tree"
doc=doc/knowledge-base/research/synthetic-probe.rst
printf '%s\n' '.. _knowledge-base-research-synthetic-probe:' '' '===============' \
  'Synthetic probe' '===============' '' ':Responsabilidad: prueba discriminante.' \
  '' 'Texto.' > "$doc"
git add "$doc"
git commit -q -m "Add an incompletely integrated probe" -m "Synthetic case: a document without disposition row or index entry."
printf '%s\n' 'knowledge-base/research/synthetic-probe.rst,Synthetic probe,Investigación,Prueba,PRESERVE,doc/knowledge-base/research/synthetic-probe.rst,NONE,Prueba discriminante,Ninguno,Ninguna' \
  >> doc/engineering/document-disposition.csv
"$py" - <<'EOF'
from pathlib import Path
p = Path("doc/knowledge-base/index.rst")
s = p.read_text(encoding="utf-8")
anchor = "   research/speech-processing-analysis\n"
assert anchor in s
p.write_text(s.replace(anchor, anchor + "   research/synthetic-probe\n", 1), encoding="utf-8")
EOF
"$py" -m tools.documentation.document_disposition --data doc/engineering/document-disposition.csv --output doc/engineering/document-disposition.rst
git add doc/engineering/document-disposition.csv doc/engineering/document-disposition.rst doc/knowledge-base/index.rst
git commit -q -m "Complete the probe integration" -m "Synthetic case: row, index entry and regenerated view together."
cd "$repo"
git worktree remove --force "$tree"
rmdir "$parent"
set +e
PYTHON="$py" bash "$repo/.agents/workspace/integration-consistency/scripts/check_integration_line.sh" "$repo" "$base..probe/reconstruction" "$out"
status=$?
echo "check_integration_line exit=$status" >&2
exit 0
