#!/bin/bash
# regenerate views, verify, commit the prepared merge; stops on any failure
cd /tmp/ehangor
export GIT_AUTHOR_NAME="Nestor Monroy" GIT_AUTHOR_EMAIL="46802445+NestorMonroy@users.noreply.github.com" GIT_COMMITTER_NAME="jcg-admin" GIT_COMMITTER_EMAIL="169318663+jcg-admin@users.noreply.github.com"
subject=$1; body=$2; mode=${3:-commit}
set -o pipefail
[ -z "$(git diff --name-only --diff-filter=U)" ] || { echo "UNRESOLVED CONFLICTS"; exit 1; }
grep -rIl '^<<<<<<< \|^>>>>>>> ' doc .agents tools tests ehangor 2>/dev/null | grep -q . && { echo "CONFLICT MARKERS"; exit 1; }
uv run --quiet python -m tools.governance.check_compliance --write >/dev/null || { echo COMPLIANCE FAIL; exit 1; }
uv run --quiet python -m tools.documentation.document_disposition --data doc/engineering/document-disposition.csv --output doc/engineering/document-disposition.rst >/dev/null || { echo DISPOSITION FAIL; exit 1; }
uv run --quiet python -m tools.documentation.check_links >/dev/null || { echo LINKS FAIL; exit 1; }
uv run --quiet python -m tools.documentation.check_toctree --root doc >/dev/null || { echo TOCTREE FAIL; exit 1; }
uv run --quiet python -m tools.governance.check_agent_workspace --git >/dev/null || { echo WORKSPACE FAIL; exit 1; }
uv run --quiet sphinx-build -E -W -q -b html doc /tmp/b143 >/tmp/b143.log 2>&1 || { echo SPHINX FAIL; tail -5 /tmp/b143.log; exit 1; }
echo checks-ok
git add -u
if [ "$mode" = amend ]; then git commit -q --amend --no-edit; else git commit -q -m "$subject" -m "$body"; fi && git log --oneline -1
