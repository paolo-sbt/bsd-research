#!/bin/sh
# Full search driver (resumable): all quadratic twists of 11a1, 37a1, 389a1, 5077a1, |d| < 10^5.
# usage: sh bsd-research/scripts/twist2_run.sh   (from the session folder)
set -e
PATH=/opt/homebrew/bin:$HOME/.elan/bin:$PATH
NS=240; NJ=7
mkdir -p bsd-research/data/twist2 bsd-research-ops/ops/scratch_t
cc -O2 -o bsd-research-ops/ops/scratch_t/twist2_sums bsd-research/scripts/twist2_sums.c
for spec in "11|[0,-1,1,-10,-20]" "37|[0,0,1,-1,0]" "389|[0,1,1,-2,0]" "5077|[0,0,1,-7,6]"; do
  N=${spec%%|*}; AIN=${spec#*|}
  for s in 1 -1; do
    T=bsd-research/data/twist2/table_${N}_$([ $s = 1 ] && echo p || echo m).txt
    [ -s $T ] || { echo "N=$N;ain=$AIN;sgn=$s;"; cat bsd-research/scripts/twist2_tables.gp; } | gp -q -f
  done
  [ -s bsd-research/data/twist2/cal_$N.txt ] || bsd-research-ops/ops/scratch_t/twist2_sums $N 3000 0 1 bsd-research/data/twist2/cal_$N.txt
done
for N in 11 37 389 5077; do
  k=0; while [ $k -lt $NS ]; do echo "$N $k $NS"; k=$((k+1)); done
done | xargs -P $NJ -L 1 sh bsd-research/scripts/twist2_worker.sh
echo ALLSHARDS_DONE
