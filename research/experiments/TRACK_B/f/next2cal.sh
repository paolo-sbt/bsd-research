#!/usr/bin/env bash
# calibration chunk for F3 at rank 2 (cwd bsd-research): larger q, fewer primes, larger cap; resumes after the last "E" line
# usage: bash research/experiments/TRACK_B/f/next2cal.sh OUT IMAX TMAX THARD QLIST K CAP
D=research/experiments/TRACK_B/f
last=$(grep '^E ' "$D/$1" 2>/dev/null | tail -1 | awk '{print $3}')
i0=$(( ${last:-0} + 1 ))
[ "$i0" -gt "$2" ] && { echo "complete"; exit 0; }
bash $D/run2_range.sh $i0 $2 $1 $3 $4 "$5" $6 "$7"
