#!/usr/bin/env bash
# Comprueba la consistencia documental de cada commit de la línea de
# integración (first-parent) de un rango Git: navegación (check_toctree),
# enlaces (check_links) y disposición documental (document_disposition
# --check-output). Uso: check_integration_line.sh <repo> <rango> [salida.tsv]
# Imprime una fila TSV por commit: commit, asunto, toctree, links, disposition.
# Código de salida: 0 si todos pasan, 1 si alguno falla. Cada commit se
# comprueba en un worktree desprendido temporal (la disposición lee Git).
set -u
repo=$1; range=$2; out=${3:-/dev/stdout}
py="${PYTHON:-$repo/.venv/bin/python}"
tmp=$(mktemp -d)
status=0
printf 'commit\tsubject\ttoctree\tlinks\tdisposition\n' > "$out"
for c in $(git -C "$repo" rev-list --first-parent --reverse "$range"); do
  git -C "$repo" worktree add -q --detach "$tmp/tree" "$c" >/dev/null 2>&1
  ( cd "$tmp/tree" && "$py" -m tools.documentation.check_toctree --root doc >/dev/null 2>&1 ); t=$?
  ( cd "$tmp/tree" && "$py" -m tools.documentation.check_links >/dev/null 2>&1 ); l=$?
  ( cd "$tmp/tree" && "$py" -m tools.documentation.document_disposition --data doc/engineering/document-disposition.csv --check-output doc/engineering/document-disposition.rst >/dev/null 2>&1 ); d=$?
  [ $t -eq 0 ] && [ $l -eq 0 ] && [ $d -eq 0 ] || status=1
  printf '%s\t%s\t%s\t%s\t%s\n' "${c:0:7}" "$(git -C "$repo" log -1 --format=%s "$c")" \
    "$([ $t -eq 0 ] && echo PASS || echo FAIL)" "$([ $l -eq 0 ] && echo PASS || echo FAIL)" \
    "$([ $d -eq 0 ] && echo PASS || echo FAIL)" >> "$out"
  git -C "$repo" worktree remove --force "$tmp/tree" >/dev/null 2>&1
done
rm -rf "$tmp"
exit $status
