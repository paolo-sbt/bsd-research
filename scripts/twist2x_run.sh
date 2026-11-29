#!/bin/sh
# Resumable search: quadratic twists of a prime-level curve E0 (conductor N in {17,19}) with
# 10^5 <= |d| < 10^6, exact twisted modular symbols. Blocks of 10^4 (index i = 0..89 covers
# [10^5+i*10^4, 10^5+(i+1)*10^4)). Each block: sums (C) then post-processing (PARI/GP).
# A finished block has data/twist2x/N/P_i.txt; an interrupted run resumes at the first missing block.
# usage: sh bsd-research/scripts/twist2x_run.sh N W M   (from the session folder)
#   shard W of M: handles the blocks i with i mod M = W (stable key), i = 0..NB-1.
# Test knobs (environment): BASE (default 100000), WIDTH (block width, default 10000), NB (number of blocks,
#   default 90), TAG (suffix of the output folder, default empty).
set -e
PATH=/opt/homebrew/bin:$HOME/.elan/bin:$PATH
N=$1
case $N in 17) AIN="[1,-1,1,-1,-14]";; 19) AIN="[0,1,1,-9,-15]";; *) echo "unknown curve" >&2; exit 2;; esac
W=${2:-0}; M=${3:-1}; BASE=${BASE:-100000}; WIDTH=${WIDTH:-10000}; NB=${NB:-90}
D=bsd-research/data/twist2x/$N$TAG; mkdir -p $D bsd-research-ops/ops/scratch_t bsd-research/data/twist2
BIN=bsd-research-ops/ops/scratch_t/twist2x_sums_$N
cc -O2 -o $BIN bsd-research/scripts/twist2hi_sums.c
for s in 1 -1; do
  T=bsd-research/data/twist2/table_${N}_$([ $s = 1 ] && echo p || echo m).txt
  [ -s $T ] || { echo "N=$N;ain=$AIN;sgn=$s;"; cat bsd-research/scripts/twist2_tables.gp; } | gp -q -f
done
CAL=bsd-research/data/twist2/cal_$N.txt
[ -s $CAL ] || { cc -O2 -o $BIN.cal bsd-research/scripts/twist2_sums.c; $BIN.cal $N 3000 0 1 $CAL; }
DP=$(head -1 bsd-research/data/twist2/table_${N}_p.txt | cut -d' ' -f2)
DM=$(head -1 bsd-research/data/twist2/table_${N}_m.txt | cut -d' ' -f2)
i=$W
while [ $i -lt $NB ]; do
  LO=$((BASE + i*WIDTH)); HI=$((LO + WIDTH))
  S=$D/S_$i.txt; P=$D/P_$i.txt
  if [ ! -s $P ]; then
    [ -s $S ] || $BIN $N $LO $HI $S || { echo "block $i sums failed" >&2; i=$((i+M)); continue; }
    : > $P.tmp
    { echo "N=$N;ain=$AIN;Dp=$DP;Dm=$DM;inp=\"$S\";cal=\"$CAL\";outp=\"$P.tmp\";lo=1;hi=10^9;"; cat bsd-research/scripts/twist2x_post.gp; } | gp -q -f > $D/log_$i.txt 2>&1
    if [ -s $P.tmp ] && [ "$(wc -l < $S)" = "$(wc -l < $P.tmp)" ]; then mv $P.tmp $P; else echo "block $i post failed" >&2; fi
  fi
  i=$((i+M))
done
echo TWIST2X_${N}_${W}_${M}_DONE
