#!/bin/sh
cd /tmp/wt121-obligations2
export UV_PROJECT_ENVIRONMENT=/tmp/venv121-obligations2
f=tools/governance/$1
python3 - "$f" "$2" "$3" <<'PY'
import sys
p,a,b=sys.argv[1:]
s=open(p).read(); assert s.count(a)==1,(p,a); open(p,'w').write(s.replace(a,b))
PY
r=$(uv run pytest -q -p no:cacheprovider tests/tools/governance 2>&1 | grep -E "[0-9]+ (passed|failed)" | tail -1)
cp /tmp/ev121-obl2/bak/$1 $f
r2=$(uv run pytest -q -p no:cacheprovider tests/tools/governance 2>&1 | grep -E "[0-9]+ (passed|failed)" | tail -1)
echo "$4 | anulada: $r | restaurada: $r2"
