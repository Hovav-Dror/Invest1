#!/bin/sh
# Rebuilds the "לצאת כשהשוק יקר?" draft page from Shiller's monthly data.
# Usage, from the repo root:  sh scripts/cape_timing/run.sh [python]
# Needs pandas, numpy and xlrd (xlrd reads the old .xls format).
set -e
PY=${1:-python3}
HERE=$(cd "$(dirname "$0")" && pwd)
ROOT=$(cd "$HERE/../.." && pwd)
XLS="$ROOT/data/raw/shiller_ie_data.xls"
OUT=${OUT:-"$ROOT/build/cape_timing"}
mkdir -p "$OUT"
"$PY" "$HERE/buckets.py" "$XLS" "$HERE" "$OUT/R.pkl"
"$PY" "$HERE/tables.py" "$XLS" "$HERE" "$OUT/R.pkl" "$OUT/page.json"
"$PY" "$HERE/svg.py" "$OUT/page.json" "$OUT/svgs.json"
"$PY" "$HERE/build.py" "$OUT/page.json" "$OUT/svgs.json" "$HERE/template.html" "$OUT/cape-timing.html"
echo "Wrote $OUT/cape-timing.html"
