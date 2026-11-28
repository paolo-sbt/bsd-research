#!/usr/bin/env bash
# run_sweep.sh - run scripts/bsd_verify.py over conductors [NMIN, NMAX] in chunks of
# CHUNK conductors, JOBS processes at a time, then merge into data/bsd_verification.csv.
# Chunks already present in data/sweep/ are not recomputed.
# Usage: scripts/run_sweep.sh NMIN NMAX [CHUNK] [JOBS]      (from the repository root)
set -eu
nmin="$1"; nmax="$2"; chunk="${3:-500}"; jobs="${4:-4}"
mkdir -p data/sweep
a="$nmin"
while [ "$a" -le "$nmax" ]; do
  b=$(( a + chunk - 1 )); [ "$b" -gt "$nmax" ] && b="$nmax"
  f="data/sweep/n$(printf '%06d' "$a")_$(printf '%06d' "$b").csv"
  [ -f "$f" ] || echo "$a $b $f"
  a=$(( b + 1 ))
done | xargs -n 3 -P "$jobs" sh -c 'python3 scripts/bsd_verify.py "$0" "$1" "$2" 2>>data/sweep/checks.log | grep -v "stack size"'
python3 scripts/merge_sweep.py
