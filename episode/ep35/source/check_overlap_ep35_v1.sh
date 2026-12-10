#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
EP="$(cd "$ROOT/.." && pwd)"
D=597.211429
mkdir -p "$EP/QC"
for f in "$EP/QC"/overlap_ep35_*.txt; do [[ ! -e "$f" ]] || rm -f "$f"; done
node "$ROOT/overlap.js" 0 150 0.5 > "$EP/QC/overlap_ep35_01.txt" & P1=$!
node "$ROOT/overlap.js" 150.5 300 0.5 > "$EP/QC/overlap_ep35_02.txt" & P2=$!
node "$ROOT/overlap.js" 300.5 450 0.5 > "$EP/QC/overlap_ep35_03.txt" & P3=$!
node "$ROOT/overlap.js" 450.5 "$D" 0.5 > "$EP/QC/overlap_ep35_04.txt" & P4=$!
wait "$P1"; wait "$P2"; wait "$P3"; wait "$P4"
TOTAL=$(cat "$EP/QC"/overlap_ep35_*.txt | wc -l)
if (( TOTAL != 0 )); then cat "$EP/QC"/overlap_ep35_*.txt; echo "OVERLAP_FAIL: $TOTAL" >&2; exit 2; fi
printf 'Overlap checks passed: 4 ranges, 0.5 s, 0 collisions/errors.\n'
