#!/usr/bin/env bash
# s16_sat_run.sh FIRST LAST OUTDIR [W K] - stage 1 of the saturation / height certificate (scripts/s16_sat.py)
# for the rank-1 classes with FIRST <= N <= LAST, in blocks of 250 conductors aligned to multiples of 250
# (stable keys); this worker takes the blocks whose index (N / 250) is congruent to W modulo K (default 0, 1).
# One block = one python process (cypari2, one thread); the block file sat_<lo>_<hi>.csv is written as .part by
# the process and renamed when complete, blocks whose file exists are skipped (resumable). One line per block.
# Per-curve time limit: S16_CURVE_LIMIT seconds (default 120). Run from the repository root (bsd-research).
set -euo pipefail
export PATH="/opt/homebrew/bin:$PATH"
first=$1; last=$2; out=$3; w=${4:-0}; k=${5:-1}
mkdir -p "$out"
a=$(( first / 250 * 250 ))
while [ "$a" -le "$last" ]; do
  b=$(( a + 249 ))
  if [ $(( (a / 250) % k )) -eq "$w" ]; then
    lo=$(( a < first ? first : a )); hi=$(( b > last ? last : b ))
    f=$(printf "%s/sat_%06d_%06d.csv" "$out" "$lo" "$hi")
    if [ ! -s "$f" ]; then
      t0=$(date +%s)
      python3 scripts/s16_sat.py "$lo" "$hi" "$f" > "$f.log" 2>&1 || { echo "block $lo-$hi failed (see $f.log)"; exit 1; }
      [ -s "$f" ] || { echo "block $lo-$hi: no output"; exit 1; }
      [ "$(tail -n 1 "$f")" = "#complete $lo $hi" ] || { echo "block $lo-$hi incomplete (see $f.log)"; exit 1; }
      nrows=$(grep -vc '^#' "$f" || true)
      nok=$(python3 -c 'import csv, sys; r = [x for x in csv.DictReader(l for l in open(sys.argv[1]) if not l.startswith("#"))]; print(sum(x["sat_cert"] == "1" for x in r))' "$f")
      rm -f "$f.log"
      echo "block $lo-$hi done in $(( $(date +%s) - t0 )) s: $(( nrows - 1 )) rows, sat_cert=1 $nok"
    fi
  fi
  a=$(( a + 250 ))
done
echo "range $first-$last worker $w/$k complete"
