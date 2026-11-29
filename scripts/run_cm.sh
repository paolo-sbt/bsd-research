#!/bin/sh
# CE.CM driver: resumable independent single-process shards (one gp process each), at most JOBS at once.
# usage (from the research folder): sh scripts/run_cm.sh   [env: JOBS=3 SH=500 KMAX=10000 FAM=M|C]
# FAM restricts the run to one family; the final summary runs once, after both families have finished.
PATH=/opt/homebrew/bin:$HOME/.elan/bin:$PATH
cd "$(dirname "$0")/.." || exit 1
JOBS=${JOBS:-3}; SH=${SH:-500}; KMAX=${KMAX:-10000}; FAM=${FAM:-}
mkdir -p data/cm/shards
gen() {
  k=-$KMAX; while [ $k -lt $KMAX ]; do e=$((k+SH-1)); [ $e -gt $KMAX ] && e=$KMAX; echo "M $k $e"; k=$((k+SH)); done
  k=1; while [ $k -le $KMAX ]; do e=$((k+SH-1)); [ $e -gt $KMAX ] && e=$KMAX; echo "C $k $e"; k=$((k+SH)); done
}
gen | { if [ -n "$FAM" ]; then grep "^$FAM "; else cat; fi; } | xargs -P $JOBS -L 1 sh -c '
  fam=$0; lo=$1; hi=$2; out=data/cm/shards/${fam}_${lo}_${hi}.txt
  echo "fam=\"$fam\";klo=$lo;khi=$hi;outf=\"$out\";STACKMB=1500;NAN_MAX=10^12;MS_NMAX=2500;TMO=120;" > data/cm/shards/.hdr_${fam}_${lo}
  cat data/cm/shards/.hdr_${fam}_${lo} scripts/cm_family.gp | gp -q -f > data/cm/shards/log_${fam}_${lo}_${hi}.txt 2>&1'
if [ -n "$FAM" ]; then
  touch data/cm/shards/.done_$FAM
  [ -f data/cm/shards/.done_M ] && [ -f data/cm/shards/.done_C ] || { echo "CM_FAMILY_DONE $FAM"; exit 0; }
  mkdir data/cm/shards/.final_lock 2>/dev/null || { echo "CM_FAMILY_DONE $FAM"; exit 0; }
  trap 'rmdir data/cm/shards/.final_lock' EXIT
fi
python3 -I scripts/cm_summarize.py > data/cm/summary.txt
head -400 data/cm/cm_flagged.csv > data/cm/flagged_head.csv
python3 -I scripts/cm_indep.py data/cm/flagged_head.csv data/cm/indep_check.csv 100000000000 > data/cm/indep.log 2>&1
echo CM_DONE
