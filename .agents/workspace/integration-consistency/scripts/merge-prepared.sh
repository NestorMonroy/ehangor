#!/bin/bash
# merge ws/<branch> into the integration branch preparing shared views in the same commit
cd /tmp/ehangor
export GIT_AUTHOR_NAME="Nestor Monroy" GIT_AUTHOR_EMAIL="46802445+NestorMonroy@users.noreply.github.com" GIT_COMMITTER_NAME="jcg-admin" GIT_COMMITTER_EMAIL="169318663+jcg-admin@users.noreply.github.com"
b=$1; body=$2
git merge --no-ff --no-commit ws/$b >/tmp/m143.log 2>&1; rc=$?
if [ $rc -ne 0 ]; then echo "MERGE CONFLICT"; git diff --name-only --diff-filter=U; exit 1; fi
echo "merged (uncommitted) ws/$b"
