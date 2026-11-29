#!/usr/bin/env bash
# run_range.sh NLO NHI OUTFILE [EXTRA gp assignments]   (run from the bsd-research directory)
set -u
NLO="$1"; NHI="$2"; OUT="$3"; EXTRA="${4:-}"
IN="data/s16_b_d/input_rank2_N1e4.txt"
MB="${PSMAX_MB:-${PARI_STACK_MB:-${STACK_MB:-2048}}}"
if [ -f "$OUT" ] && grep -q "^END|$NLO|$NHI" "$OUT"; then echo "already complete: $OUT"; exit 0; fi
echo "INFILE=\"$IN\"; NLO=$NLO; NHI=$NHI; $EXTRA read(\"experiments/s16_b_a/mt2.gp\");" | nice -n 10 gp -q -D parisizemax="${MB}M" -D nbthreads=1 > "$OUT.tmp" 2>&1
mv "$OUT.tmp" "$OUT"
