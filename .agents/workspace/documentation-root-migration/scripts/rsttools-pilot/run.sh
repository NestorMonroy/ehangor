#!/bin/bash
# Piloto de conversión fuera del repositorio. Uso: run.sh WORKTREE
set -u
WT=$1; P=/tmp/pilot130
export UV_PROJECT_ENVIRONMENT=/tmp/venv130-rsttools
cd "$WT"
rm -rf $P/repo $P/md-corrected && mkdir -p $P/repo
cp -r docs tools README.md LICENSE pyproject.toml $P/repo/ && rm -rf $P/repo/docs/build && mkdir -p $P/repo/third_party/ffmpeg && cp third_party/ffmpeg/SOURCE.md $P/repo/third_party/ffmpeg/
PYTHONPATH="$WT" uv run -q python $P/scripts/precorrect.py $P/repo/docs/source > $P/precorrect.log; echo "precorrect rc=$?"
cp -r $P/repo $P/md-corrected
PATHS=$(python3 -c "import csv;print(' '.join(r['path'] for r in csv.DictReader(open('$P/repo/docs/source/engineering/document-disposition.csv')) if r['conversion']=='CONVERT'))")
uv run -q python -m tools.documentation.convert_markdown --root $P/repo --paths $PATHS > $P/convert.log; echo "convert rc=$?"; tail -1 $P/convert.log
R=$P/repo
uv run -q python -m tools.documentation.check_links --root $R > $P/links.log; echo "links rc=$?"; tail -1 $P/links.log
uv run -q python -m tools.requirements.check_requirements_model --root $R > $P/requirements.log; echo "requirements rc=$?"; tail -2 $P/requirements.log
uv run -q python -m tools.governance.check_compliance --root $R > $P/compliance.log; echo "compliance rc=$?"; tail -2 $P/compliance.log
uv run -q python -m tools.documentation.check_toctree --root $R/docs/source > $P/toctree.log; echo "toctree rc=$?"; tail -2 $P/toctree.log
uv run -q python -m tools.documentation.compare_conversion --root $P/md-corrected --compare-root $R --json $P/compare.json --accept /tmp/ev130/rsttools-pilot-accepted.json > $P/compare.log 2>&1; echo "compare rc=$?"; tail -2 $P/compare.log
