#!/bin/sh
# One shard: sums (C) then post-processing (PARI/GP).  usage: twist2_worker.sh N K NSHARDS   (run from the session folder)
N=$1; K=$2; NS=$3; DMAX=100000
PATH=/opt/homebrew/bin:$HOME/.elan/bin:$PATH
case $N in 11) AIN="[0,-1,1,-10,-20]";; 37) AIN="[0,0,1,-1,0]";; 389) AIN="[0,1,1,-2,0]";; 5077) AIN="[0,0,1,-7,6]";; esac
DIR=bsd-research/data/twist2/shards; mkdir -p $DIR
S=$DIR/S_${N}_$K.txt; P=$DIR/P_${N}_$K.txt
BIN=${TWIST2_BIN:-bsd-research-ops/ops/scratch_t/twist2_sums}
CAL=bsd-research/data/twist2/cal_$N.txt
DP=$(head -1 bsd-research/data/twist2/table_${N}_p.txt | cut -d' ' -f2)
DM=$(head -1 bsd-research/data/twist2/table_${N}_m.txt | cut -d' ' -f2)
[ -s $P ] && exit 0
[ -s $S ] || $BIN $N $DMAX $K $NS $S || exit 1
: > $P.tmp
{ echo "N=$N;ain=$AIN;Dp=$DP;Dm=$DM;inp=\"$S\";cal=\"$CAL\";outp=\"$P.tmp\";lo=1;hi=10^9;"; cat bsd-research/scripts/twist2_post.gp; } | gp -q -f > $DIR/log_${N}_$K.txt 2>&1
if [ -s $P.tmp ] && [ "$(wc -l < $P.tmp)" = "$(wc -l < $S)" ]; then mv $P.tmp $P; else echo "shard $N $K failed" >&2; exit 1; fi
