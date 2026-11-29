#!/usr/bin/env bash
# usage (cwd bsd-research): bash research/experiments/TRACK_B/f/run_oos.sh a|b TMAX
# TMAX (seconds) is capped so that the run stops by itself before 22:03Z of 2026-11-29.
D=research/experiments/TRACK_B/f
left=$(( $(date -u -j -f "%Y-%m-%dT%H:%M:%SZ" "2026-11-29T22:03:00Z" +%s) - $(date -u +%s) ))
t=$2; [ "$left" -lt "$t" ] && t=$left
[ "$t" -le 0 ] && exit 0
echo "read(\"$D/f_oos.gp\"); runoos(\"$D/in_oos_$1.txt\",\"$D/t1_oos_$1.txt\",$t)" | nice -n 10 gp -q -s 1000M -D parisizemax=${PARI_STACK_MB:-2500}M -D nbthreads=1 > /dev/null
