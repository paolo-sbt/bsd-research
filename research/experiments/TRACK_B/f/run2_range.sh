#!/usr/bin/env bash
# usage (cwd bsd-research): bash research/experiments/TRACK_B/f/run2_range.sh I0 I1 OUT TMAX THARD [QLIST] [K] [CAP]
D=research/experiments/TRACK_B/f
echo "read(\"$D/f_rank2.gp\"); run2(\"$D/in_rank2.txt\",$1,$2,${6:-[5,7]},\"$D/$3\",$4,$5,${7:-6},${8:-10^6})" | nice -n 10 gp -q -s 1000M -D nbthreads=1
