#!/usr/bin/env bash
# sel50k_run.sh NMIN NMAX [OUTDIR] - run scripts/sel50k_2part.py over the conductors
# NMIN <= N < NMAX in blocks of 500 conductors aligned to multiples of 500 (stable keys, K10).
# Block [a, a+500) writes OUTDIR/sel50k_<a>_<a+500>.csv.part and the driver renames it to
# .csv when the block is complete (K17); a block whose .csv exists is skipped, so the run is
# resumable and a finished range returns at once. One process at a time.
# Stack: PARI_STACK_MB or STACK_MB (default 1000), capped at 3686 by the driver (K3).
# Run from the repository root (bsd-research). Default OUTDIR: data/sel50k.
set -euo pipefail
nmin=$1; nmax=$2; out=${3:-data/sel50k}
[ $(( nmin % 500 )) -eq 0 ] && [ $(( nmax % 500 )) -eq 0 ] || { echo "NMIN, NMAX must be multiples of 500"; exit 1; }
mkdir -p "$out"
a=$nmin
while [ "$a" -lt "$nmax" ]; do
  b=$(( a + 500 ))
  f="$out/sel50k_${a}_${b}.csv"
  if [ ! -s "$f" ]; then
    t0=$(date +%s)
    python3 scripts/sel50k_2part.py "$a" "$b" "$f" || { echo "block $a-$b failed"; exit 1; }
    [ -s "$f" ] || { echo "block $a-$b: no output"; exit 1; }
    echo "block $a-$b done in $(( $(date +%s) - t0 )) s"
  fi
  a=$b
done
echo "range $nmin-$nmax complete"
