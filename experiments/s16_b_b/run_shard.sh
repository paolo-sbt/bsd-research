#!/bin/bash
# run_shard.sh TIER SHK SHW "PRIMES" OUT DEADLINE_EPOCH TMAX CHK CURVES WLO WHI WSS [OUT2]
# Runs pbsd.gp on the curves with N mod SHK == SHW; appends one line per (curve, p) to OUT; resumable.
# Paths are relative to the directory of this script (the script changes to it). Stack from PARI_STACK_MB (default 1024).
set -u
cd "$(dirname "$0")" || exit 2
tier=$1; shk=$2; shw=$3; primes=$4; out=$5; dl=$6; tmax=$7; chk=$8; curves=$9; wlo=${10}; whi=${11}; wss=${12}; out2=${13:-}
st=${PARI_STACK_MB:-1024}
drv=$(mktemp ./drv.XXXXXX)
cat > "$drv" <<EOD
default(parisizemax,"${st}M");
TIER=$tier; OUT="$out"; CURVES="$curves"; SHK=$shk; SHW=$shw; PRIMES=[$primes]; DEADLINE=$dl; TMAX=$tmax; CHK=$chk; WLO=$wlo; WHI=$whi; WSS=$wss; OUT2="$out2";
read("pbsd.gp");
run();
quit
EOD
nice -n 10 gp -q "$drv" < /dev/null
rc=$?
rm -f "$drv"
exit $rc
