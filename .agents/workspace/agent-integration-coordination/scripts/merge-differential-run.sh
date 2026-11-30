#!/bin/bash
# usage: merge.sh branch "body"  — merges ws/<branch> without touching shared views
cd /tmp/ehangor
export GIT_AUTHOR_NAME="Nestor Monroy" GIT_AUTHOR_EMAIL="46802445+NestorMonroy@users.noreply.github.com" GIT_COMMITTER_NAME="jcg-admin" GIT_COMMITTER_EMAIL="169318663+jcg-admin@users.noreply.github.com"
b=$1; body=$2
base=$(git merge-base HEAD ws/$b)
bad=$(git diff --name-only $base ws/$b | grep -E 'document-disposition\.(csv|rst)$|knowledge-base/index\.rst$|reference-inventory\.rst$|compliance-matrix\.rst$|execution-register\.rst$|continuity-plan\.rst$|risk-list\.rst$')
echo "forbidden-touched: ${bad:-none}" | tee -a /tmp/ctx142/merge-log.txt
echo "$b $(git rev-parse --short ws/$b) commits=$(git rev-list --count $base..ws/$b)" >> /tmp/ctx142/merge-log.txt
git merge --no-ff ws/$b -m "Merge ws/$b into research" -m "$body" >/tmp/m142.log 2>&1 || { echo "MERGE FAILED"; git diff --name-only --diff-filter=U; exit 1; }
git log --oneline -1
