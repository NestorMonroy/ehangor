#!/usr/bin/env bash
# Comprueba la consistencia de cada commit de la línea de integración
# (first-parent) de un rango: navegación (check_toctree), enlaces
# (check_links), disposición y vista al día (document_disposition
# --check-output) y, si el commit ya tiene el verificador, manifiestos del
# workspace de agentes (check_agent_workspace --git). Sucesor de
# check_integration_line.sh (conservado tal como se ejecutó): guarda la
# salida de cada verificador, distingue N/A de FAIL y limpia al
# interrumpirse.
#
# Uso: check-integration-line.sh <repo> <rango> [salida.tsv] [dir-registros]
# Variable PYTHON: intérprete con las dependencias del repositorio.
# Código de salida: 0 si ningún commit falla, 1 si alguno falla.
set -u
repo=$1; range=$2; out=${3:-/dev/stdout}; logs=${4:-}
py="${PYTHON:-$repo/.venv/bin/python}"
tmp=$(mktemp -d)
cleanup() {
  git -C "$repo" worktree remove --force "$tmp/tree" >/dev/null 2>&1
  rm -rf "$tmp"
}
trap cleanup EXIT INT TERM
[ -n "$logs" ] && mkdir -p "$logs"
status=0
printf 'commit\tsubject\ttoctree\tlinks\tdisposition\tworkspace\n' > "$out"
run() {  # nombre, órdenes...: imprime PASS/FAIL y guarda la salida
  local name=$1; shift
  local log=/dev/null; [ -n "$logs" ] && log="$logs/$c-$name.log"
  if ( cd "$tmp/tree" && "$@" ) >"$log" 2>&1; then echo PASS; else echo FAIL; fi
}
for c in $(git -C "$repo" rev-list --first-parent --reverse "$range"); do
  c=$(git -C "$repo" rev-parse --short=7 "$c")
  git -C "$repo" worktree add -q --detach "$tmp/tree" "$c" >/dev/null 2>&1
  t=$(run toctree "$py" -m tools.documentation.check_toctree --root doc)
  l=$(run links "$py" -m tools.documentation.check_links)
  d=$(run disposition "$py" -m tools.documentation.document_disposition \
      --data doc/engineering/document-disposition.csv \
      --check-output doc/engineering/document-disposition.rst)
  if [ -f "$tmp/tree/tools/governance/check_agent_workspace.py" ]; then
    w=$(run workspace "$py" -m tools.governance.check_agent_workspace --git)
  else
    w=N/A
  fi
  for r in "$t" "$l" "$d" "$w"; do [ "$r" = FAIL ] && status=1; done
  printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$c" "$(git -C "$repo" log -1 --format=%s "$c")" \
    "$t" "$l" "$d" "$w" >> "$out"
  git -C "$repo" worktree remove --force "$tmp/tree" >/dev/null 2>&1
done
exit $status
