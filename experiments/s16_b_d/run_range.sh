#!/usr/bin/env bash
# run_range.sh NLO NHI OUTFILE [QS] [INFILE]  -- run d2_test.gp on the rank-2 classes with NLO <= N < NHI
# (run from the bsd-research directory)
set -u
NLO="$1"; NHI="$2"; OUT="$3"; QS="${4:-[5,7,11,13]}"; IN="${5:-data/s16_b_d/input_rank2_N1e4.txt}"
EXTRA="${6:-}"
MB="${PSMAX_MB:-${PARI_STACK_MB:-${STACK_MB:-4096}}}"
echo "INFILE=\"$IN\"; NLO=$NLO; NHI=$NHI; QS=$QS; $EXTRA read(\"experiments/s16_b_d/d2_test.gp\");" | nice -n 10 gp -q -D parisizemax="${MB}M" -D nbthreads=1 2>&1 | tee "$OUT"
