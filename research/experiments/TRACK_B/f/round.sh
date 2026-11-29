#!/usr/bin/env bash
# one round (cwd bsd-research): three independent single-thread chunks, each stopping by itself in under 2 minutes
D=research/experiments/TRACK_B/f
bash $D/next1.sh t1.txt 2299 100 > /dev/null 2>&1 &
bash $D/next1.sh t1_b.txt 2861 100 > /dev/null 2>&1 &
bash $D/next2.sh t2.txt ${2:-119} 85 106 "[5,7]" 6 "10^6" > /dev/null 2>&1
wait
for f in t1 t1_b t2; do echo "$f $(grep '^E' $D/$f.txt | tail -1)"; done
