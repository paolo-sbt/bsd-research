#!/bin/sh
# run from the folder bsd-research: sh research/experiments/S1.G3/b2_big.sh N delta
# B2 series to X=3e8 for m in {1,2,3,5,7,11,13}, small sigma only; one process at a time.
E=research/experiments/S1.G3
N=$1; d=$2
[ -x $E/b2_series2 ] || cc -O2 -o $E/b2_series2 $E/b2_series2.c -lm
for m in 1 2 3 5 7 11 13; do
  $E/b2_series2 $N $d $m 300000000 5000000 0.005,0.0075,0.01,0.015,0.02,0.025,0.03,0.04,0.05,0.06,0.08,0.1 > $E/b2big/s_${N}_${d}_m$m.txt
done
echo done > $E/b2big/DONE_${N}_${d}
