#!/usr/bin/env bash
# run_cond500k.sh - extended sweep over conductors 10000 <= N < 500000 in blocks of 1000, JOBS
# processes at a time (separate processes, no multiprocessing), resumable (finished blocks have a
# .json summary in data/sweep_hi/). Then summarize into data/summary_cond500k.json.
# Independent shards (disjoint ranges, aligned to 1000) may run concurrently; the summary covers all finished blocks.
# Usage: scripts/run_cond500k.sh [NMIN NMAX JOBS]     (repository root; default 10000 499999 2)
set -eu
nmin="${1:-10000}"; nmax="${2:-499999}"; jobs="${3:-2}"
mkdir -p data/sweep_hi
scripts/fetch_allbsd_blocks.sh "$nmin" "$nmax"
a="$nmin"
while [ "$a" -le "$nmax" ]; do
  b=$(( a + 999 )); [ "$b" -gt "$nmax" ] && b="$nmax"
  [ -f "data/sweep_hi/n$(printf '%06d' "$a")_$(printf '%06d' "$b").json" ] || echo "$a $b"
  a=$(( b + 1 ))
done | xargs -n 2 -P "$jobs" sh -c 'python3 scripts/cond_block.py "$0" "$1" data/sweep_hi'
python3 scripts/summarize_cond500k.py
