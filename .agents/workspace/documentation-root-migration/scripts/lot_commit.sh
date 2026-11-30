#!/bin/bash
# lot_commit.sh LOT "subject" "body"
set -euo pipefail
cd /tmp/ehangor
python3 /tmp/ev130/sync_disposition.py
git add -A doc README.md
uv run --quiet python -m tools.documentation.document_disposition --data doc/engineering/document-disposition.csv --output $(ls doc/engineering/document-disposition.rst 2>/dev/null || echo doc/engineering/document-disposition.md) | tail -1
for c in "tools.documentation.check_links" "tools.requirements.check_requirements_model" "tools.governance.check_compliance" "tools.documentation.check_toctree --root doc" "tools.documentation.check_report_identity"; do uv run --quiet python -m $c > /tmp/ev130/c.out 2>&1 || { echo "FAIL $c"; tail -5 /tmp/ev130/c.out; exit 1; }; done
rm -rf /tmp/b130; uv run --quiet sphinx-build -E -W --keep-going -q -b html doc /tmp/b130 > /tmp/ev130/b.out 2>&1 || { echo "FAIL sphinx"; head -10 /tmp/ev130/b.out; exit 1; }
git add -A doc README.md
GIT_AUTHOR_NAME="Nestor Monroy" GIT_AUTHOR_EMAIL="46802445+NestorMonroy@users.noreply.github.com" GIT_COMMITTER_NAME="jcg-admin" GIT_COMMITTER_EMAIL="169318663+jcg-admin@users.noreply.github.com" git commit -q -m "$2" -m "$3"
git log --oneline -1
git worktree remove --force /tmp/ev130/lots/before-$1
