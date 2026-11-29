#!/bin/sh
# One curve, single process, resumable: tables, calibration, then all shards sequentially.
# usage: sh bsd-research/scripts/twist2_curve.sh N   (from the session folder)
set -e
N=$1; NS=240
PATH=/opt/homebrew/bin:$HOME/.elan/bin:$PATH
case $N in 11) AIN="[0,-1,1,-10,-20]";; 37) AIN="[0,0,1,-1,0]";; 389) AIN="[0,1,1,-2,0]";; 5077) AIN="[0,0,1,-7,6]";; *) echo "unknown curve" >&2; exit 2;; esac
mkdir -p bsd-research/data/twist2 bsd-research-ops/ops/scratch_t
BIN=bsd-research-ops/ops/scratch_t/twist2_sums_$N
cc -O2 -o $BIN bsd-research/scripts/twist2_sums.c
for s in 1 -1; do
  T=bsd-research/data/twist2/table_${N}_$([ $s = 1 ] && echo p || echo m).txt
  [ -s $T ] || { echo "N=$N;ain=$AIN;sgn=$s;"; cat bsd-research/scripts/twist2_tables.gp; } | gp -q -f
done
[ -s bsd-research/data/twist2/cal_$N.txt ] || $BIN $N 3000 0 1 bsd-research/data/twist2/cal_$N.txt
k=0
while [ $k -lt $NS ]; do
  TWIST2_BIN=$BIN sh bsd-research/scripts/twist2_worker.sh $N $k $NS || echo "shard $N $k failed" >&2
  k=$((k+1))
done
echo "CURVE_${N}_DONE"
