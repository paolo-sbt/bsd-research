#!/bin/sh
# Single-process resumable search: quadratic twists of 11a1 with 10^5 <= |d| < 10^6 (exact twisted modular symbols).
# Block i covers [10^5+i*10^4, 10^5+(i+1)*10^4), i=0..89; each block: sums (C) then post-processing (PARI/GP).
# A finished block has data/twist2hi/P_i.txt; interrupted runs resume at the first missing block.
# usage: sh bsd-research/scripts/twist2hi_run.sh [FIRST_BLOCK LAST_BLOCK]   (from the session folder)
set -e
PATH=/opt/homebrew/bin:$HOME/.elan/bin:$PATH
N=11; AIN="[0,-1,1,-10,-20]"
B0=${1:-0}; B1=${2:-89}
D=bsd-research/data/twist2hi; mkdir -p $D bsd-research-ops/ops/scratch_t
BIN=bsd-research-ops/ops/scratch_t/twist2hi_sums
cc -O2 -o $BIN bsd-research/scripts/twist2hi_sums.c
CAL=bsd-research/data/twist2/cal_$N.txt
DP=$(head -1 bsd-research/data/twist2/table_${N}_p.txt | cut -d' ' -f2)
DM=$(head -1 bsd-research/data/twist2/table_${N}_m.txt | cut -d' ' -f2)
i=$B0
while [ $i -le $B1 ]; do
  LO=$((100000 + i*10000)); HI=$((LO + 10000))
  S=$D/S_$i.txt; P=$D/P_$i.txt
  if [ ! -s $P ]; then
    [ -s $S ] || $BIN $N $LO $HI $S || { echo "block $i sums failed" >&2; i=$((i+1)); continue; }
    : > $P.tmp
    { echo "N=$N;ain=$AIN;Dp=$DP;Dm=$DM;inp=\"$S\";cal=\"$CAL\";outp=\"$P.tmp\";lo=1;hi=10^9;"; cat bsd-research/scripts/twist2hi_post.gp; } | gp -q -f > $D/log_$i.txt 2>&1
    if [ -s $P.tmp ] && [ "$(wc -l < $P.tmp)" = "$(wc -l < $S)" ]; then mv $P.tmp $P; else echo "block $i post failed" >&2; fi
  fi
  i=$((i+1))
done
echo TWIST2HI_DONE
