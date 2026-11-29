#!/usr/bin/env bash
# one further chunk of T1 (cwd bsd-research): resumes after the last "E" line of OUT, stops by itself after TMAX seconds
# usage: bash research/experiments/TRACK_B/f/next1.sh OUT IMAX [TMAX] [QLIST]
D=research/experiments/TRACK_B/f
last=$(grep '^E ' "$D/$1" 2>/dev/null | tail -1 | awk '{print $3}')
i0=$(( ${last:-0} + 1 ))
[ "$i0" -gt "$2" ] && { echo "complete"; exit 0; }
bash $D/run1_chunk.sh $i0 $2 $1 ${3:-95} "${4:-[5,7,11,13]}"
