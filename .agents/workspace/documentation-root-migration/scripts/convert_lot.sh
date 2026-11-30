#!/bin/bash
# Uso: convert_lot.sh NOMBRE PREFIJO... ; convierte las filas CONVERT de la matriz bajo esos prefijos
set -euo pipefail
cd /tmp/ehangor
lot=$1; shift
paths=$(python3 - "$@" <<'PY'
import csv,sys
pre=sys.argv[1:]
rows=csv.DictReader(open('doc/engineering/document-disposition.csv',encoding='utf-8'))
out=[r['path'] for r in rows if r['conversion']=='CONVERT' and any(r['path']==p or r['path'].startswith(p) for p in pre)]
print(' '.join(out))
PY
)
echo "lot $lot: $(echo $paths | wc -w) documents"
before=/tmp/ev130/lots/before-$lot
rm -rf $before; git worktree add -q --detach $before HEAD
uv run --quiet python -m tools.documentation.convert_markdown --documentation-root doc --paths $paths > /tmp/ev130/lots/$lot-convert.log
tail -3 /tmp/ev130/lots/$lot-convert.log
uv run --quiet python -m tools.documentation.compare_conversion --root $before --documentation-root doc --compare-root . --compare-documentation-root doc --paths $paths --accept /tmp/ev130/accepted.json --json /tmp/ev130/lots/$lot-compare.json > /tmp/ev130/lots/$lot-compare.log || { echo "compare rc=$?"; tail -20 /tmp/ev130/lots/$lot-compare.log; exit 1; }
tail -3 /tmp/ev130/lots/$lot-compare.log
