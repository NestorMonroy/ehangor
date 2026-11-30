#!/bin/bash
# usage: merge.sh branch "body"
cd /tmp/ehangor
export GIT_AUTHOR_NAME="Nestor Monroy" GIT_AUTHOR_EMAIL="46802445+NestorMonroy@users.noreply.github.com" GIT_COMMITTER_NAME="jcg-admin" GIT_COMMITTER_EMAIL="169318663+jcg-admin@users.noreply.github.com"
b=$1; body=$2
git merge --no-ff ws/$b -m "Merge ws/$b into the research branch" -m "$body" >/tmp/m.log 2>&1
u=$(git diff --name-only --diff-filter=U)
[ -z "$u" ] && { git log --oneline -1; exit 0; }
echo "conflicts: $u"
for f in $u; do
  case $f in
    doc/engineering/document-disposition.rst) git checkout --ours $f;;
    doc/engineering/document-disposition.csv) python3 - "$f" <<'PY'
import sys,re
p=sys.argv[1]; t=open(p,encoding='utf-8').read()
t=re.sub(r'^<<<<<<< [^\n]*\n','',t,flags=re.M); t=re.sub(r'^=======\n','',t,flags=re.M); t=re.sub(r'^>>>>>>> [^\n]*\n','',t,flags=re.M)
open(p,'w',encoding='utf-8').write(t)
PY
    ;;
    doc/knowledge-base/index.rst) python3 /tmp/ctx141/fix_index.py;;
    *) echo "UNHANDLED $f"; exit 1;;
  esac
done
uv run --quiet python -m tools.documentation.document_disposition --data doc/engineering/document-disposition.csv --output doc/engineering/document-disposition.rst | tail -1
git add -A && git commit -q -m "Merge ws/$b into the research branch" -m "$body

Conflicts resolved by keeping both sides' new rows and index entries;
the generated disposition view is regenerated." && git log --oneline -1
