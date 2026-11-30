#!/bin/bash
# Enumerate git repositories under /tmp (read-only queries)
cd /tmp
find /tmp -maxdepth 5 \( -name node_modules -o -name .venv -o -path '/tmp/venv*' -o -path '/tmp/build*' -o -path '/tmp/tmp*' -o -path '/tmp/ev*' -o -path '/tmp/w141-*' -o -path '/tmp/b1[0-9]*' -o -path '/tmp/claude-*' -o -path '/tmp/pytest-of-root' -o -path '/tmp/uvt' \) -prune -o -name .git -print 2>/dev/null | sort | while read g; do
  r=$(dirname "$g")
  url=$(git -C "$r" remote get-url origin 2>/dev/null || echo "-")
  br=$(git -C "$r" rev-parse --abbrev-ref HEAD 2>/dev/null)
  head=$(git -C "$r" rev-parse HEAD 2>/dev/null)
  date=$(git -C "$r" log -1 --format=%cs 2>/dev/null)
  sh=$(git -C "$r" rev-parse --is-shallow-repository 2>/dev/null)
  sp=$(git -C "$r" config core.sparseCheckout 2>/dev/null || echo false)
  pf=$(git -C "$r" config remote.origin.partialclonefilter 2>/dev/null || echo -)
  n=$(git -C "$r" rev-list --count HEAD 2>/dev/null)
  st=$(git -C "$r" status --porcelain 2>/dev/null | wc -l)
  kind=repo; [ -f "$g" ] && kind=worktree
  lic=$(ls "$r" 2>/dev/null | grep -iE '^(licen[cs]e|copying|unlicense)' | tr '\n' ',' )
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$r" "$kind" "$url" "$br" "$head" "$date" "$sh" "$sp" "$pf" "$n" "$st" "$lic"
done
