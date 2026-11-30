#!/bin/bash
# For each repo in scan.tsv: tree file count, test files, doc files, checked-out count
while IFS=$'\t' read p kind url br head date sh sp pf n st lic; do
  case "$p" in *ehangor*|/tmp/et/*|/tmp/rec121*|/tmp/scratch*|*/ffmpeg-release-9.0) continue;; esac
  t=$(git -C "$p" ls-tree -r --name-only HEAD 2>/dev/null)
  tot=$(printf '%s\n' "$t" | grep -c .)
  tests=$(printf '%s\n' "$t" | grep -Eic '(^|/)(tests?|__tests__|androidTest|spec|testing)(/|$)|(_test|\.test|Test|Tests|_spec)\.[a-z]+$')
  docs=$(printf '%s\n' "$t" | grep -Eic '(^|/)(docs?|documentation|Doc)/|\.(md|rst)$')
  co=$(cd "$p" && git ls-files -t 2>/dev/null | grep -vc '^S' )
  printf '%s\t%s\t%s\t%s\t%s\n' "$p" "$tot" "$tests" "$docs" "$co"
done < /tmp/ctx141/inv-scripts/scan.tsv
