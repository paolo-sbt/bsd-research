#!/usr/bin/env bash
# one further chunk of T2 (cwd bsd-research): resumes after the last "E" line of OUT
# usage: bash research/experiments/TRACK_B/f/next2.sh OUT IMAX TMAX THARD QLIST K CAP
D=research/experiments/TRACK_B/f
last=$(grep '^E ' "$D/$1" 2>/dev/null | tail -1 | awk '{print $3}')
i0=$(( ${last:-0} + 1 ))
[ "$i0" -gt "$2" ] && { echo "complete"; exit 0; }
echo "read(\"$D/f_rank2.gp\"); run2(\"$D/in_rank2.txt\",$i0,$2,${5:-[5,7]},\"$D/$1\",${3:-45},${4:-100},${6:-5},${7:-10^6})" | nice -n 10 gp -q -s 1000M -D nbthreads=1
