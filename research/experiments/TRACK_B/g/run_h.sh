#!/usr/bin/env bash
# usage (cwd bsd-research): bash research/experiments/TRACK_B/g/run_h.sh INFILE I0 I1 OUT TMAX [K] [NCAP] [Q] [LMAXCAP] [ONLY]
D=research/experiments/TRACK_B/g
echo "read(\"$D/g_ext.gp\"); runH(\"$D/$1\",$2,$3,${8:-5},\"$D/$4\",$5,${6:-[4,4,3]},${7:-10000000},${9:-8000},${10:-0})" | nice -n 10 gp -q -s ${STACK_MB:-1200}M -D nbthreads=1
