#!/usr/bin/env bash
# usage (cwd bsd-research): bash research/experiments/TRACK_B/g/run_g.sh I0 I1 OUT TMAX [K] [NCAP] [INFILE]
# appends to OUT; the last "E i0 done" line gives the resume index (done+1)
D=research/experiments/TRACK_B/g
echo "read(\"$D/g_num.gp\"); runG(\"$D/${7:-in_sha.txt}\",$1,$2,[5,7,11,13],\"$D/$3\",$4,${5:-8},20000,${6:-4000000})" | nice -n 10 gp -q -s ${STACK_MB:-900}M -D nbthreads=1
