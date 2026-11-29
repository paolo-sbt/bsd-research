#!/bin/bash
# Resumable single-process driver. usage: primecond_run.sh OUTDIR B A4LO A4HI NLO NHI DESC
# A shard (one a4) is complete when OUTDIR/a4_<k>.tsv exists; partial work lives in .part and is discarded on restart.
set -u
cd "$(dirname "$0")/.." || exit 1
export PATH=/opt/homebrew/bin:$PATH
OUTDIR=$1; B=$2; LO=$3; HI=$4; NLO=$5; NHI=$6; DESC=$7
mkdir -p "$OUTDIR"
for ((k=LO; k<=HI; k++)); do
  f="$OUTDIR/a4_$k.tsv"; [ -f "$f" ] && continue
  rm -f "$f.part"
  A4=$k B=$B NLO=$NLO NHI=$NHI OUT="$f.part" DESC=$DESC gp -q scripts/primecond_shard.gp </dev/null >"$f.log" 2>&1
  if grep -q '\*\*\*  *[a-z ]*error\|\*\*\*   at top' "$f.log"; then echo "shard $k failed" >&2; continue; fi
  [ -f "$f.part" ] || : > "$f.part"
  mv "$f.part" "$f"
done
echo done
