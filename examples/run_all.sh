#!/bin/sh
# All three programs on made-up data, without a download. Usage: sh examples/run_all.sh [OUT]
set -e
cd "$(dirname "$0")/.."
OUT="${1:-example_out}"
echo "== blind-check: strokes on half of the squares"; python examples/blind_example.py "$OUT/written" written
echo "== blind-check: nothing there";                  python examples/blind_example.py "$OUT/empty" empty
echo "== label-shift";                                 python examples/label_example.py "$OUT/label"
if python -c "import coremltools" 2>/dev/null; then
  echo "== neural-engine: a small random net";         python neural-engine/winner_on_mac.py tiny "$OUT/tiny"
else
  echo "== neural-engine: left out (needs a Mac and: pip install coremltools torch)"
fi
