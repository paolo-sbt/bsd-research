#!/usr/bin/env bash
# sel10k_cert_run.sh K W [W ...] -- run shards W of sel10k_cert.py (rows with N mod K == W),
# skipping shards whose output already exists; when all K shard files exist, run the summary.
# Run from bsd-research. Each shard is one process (cypari2, nbthreads 1), output .part -> final.
set -euo pipefail
K="$1"; shift
mkdir -p data/sel10k/cert
for W in "$@"; do
  OUT="data/sel10k/cert/sel10k_cert_${W}of${K}.csv"
  if [ -f "$OUT" ]; then echo "shard $W done already"; continue; fi
  echo "shard $W start $(date -u +%FT%TZ)"
  python3 scripts/sel10k_cert.py "$OUT" "$K" "$W"
  echo "shard $W end $(date -u +%FT%TZ)"
done
all=1
for ((W = 0; W < K; W++)); do [ -f "data/sel10k/cert/sel10k_cert_${W}of${K}.csv" ] || all=0; done
if [ "$all" = 1 ]; then python3 scripts/sel10k_cert_summary.py "$K"; fi
