#!/usr/bin/env bash
# shard.sh LO HI [STEP]: runs mt2.gp on conductor blocks [n, n+STEP) inside [LO, HI), one process per block,
# output data/s16_b_a/raw/r_<n>.txt (idempotent; run from the bsd-research directory)
set -u
LO="$1"; HI="$2"; STEP="${3:-200}"
mkdir -p data/s16_b_a/raw
n="$LO"
while [ "$n" -lt "$HI" ]; do
  m=$((n+STEP)); [ "$m" -gt "$HI" ] && m="$HI"
  bash experiments/s16_b_a/run_range.sh "$n" "$m" "data/s16_b_a/raw/r_$(printf %05d "$n").txt" "XCHK=12;"
  echo "block $n $m done"
  n="$m"
done
