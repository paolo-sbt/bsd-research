#!/usr/bin/env bash
# usage (cwd bsd-research): bash research/experiments/TRACK_B/f/run1_chunk.sh I0 I1 OUT TMAX [QLIST]
# appends to OUT; the last "E i0 done" line gives the resume index (done+1)
D=research/experiments/TRACK_B/f
Q="${5:-[5,7,11,13]}"
echo "read(\"$D/f_rank1.gp\"); run1(\"$D/in_rank1.txt\",$1,$2,$Q,\"$D/$3\",$4)" | nice -n 10 gp -q -s 1000M -D nbthreads=1
