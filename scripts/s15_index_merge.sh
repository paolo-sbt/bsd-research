#!/usr/bin/env bash
# s15_index_merge.sh MODE DIR OUT - concatenate the block files of MODE (r1: tw_/ht_, c10: tc_/hc_) and run
# scripts/s15_index.py on them; refuses to run unless every block 5000-9999 exists (blocks of 250).
# Writes OUT as .part and renames (done inside s15_index.py). Run from the repository root.
set -euo pipefail
mode=$1; dir=$2; out=$3
case "$mode" in r1) p1=tw; p2=ht;; c10) p1=tc; p2=hc;; *) exit 2;; esac
a=5000
while [ "$a" -le 9999 ]; do
  for p in $p1 $p2; do
    f=$(printf "%s/%s_%06d_%06d.csv" "$dir" "$p" "$a" $(( a + 249 )))
    [ -s "$f" ] || { if [ "${ALLOW_PARTIAL:-0}" = 1 ]; then echo "missing block $f (partial merge)"; else echo "missing block $f"; exit 1; fi; }
  done
  a=$(( a + 250 ))
done
tmp1=$(mktemp); tmp2=$(mktemp)
first1=$(ls "$dir"/${p1}_*.csv | head -n 1); first2=$(ls "$dir"/${p2}_*.csv | head -n 1)
head -n 1 "$first1" > "$tmp1"
head -n 1 "$first2" > "$tmp2"
for f in "$dir"/${p1}_*.csv; do grep -v -e '^#' -e '^class,' "$f" >> "$tmp1" || true; done
for f in "$dir"/${p2}_*.csv; do grep -v -e '^#' -e '^class,' "$f" >> "$tmp2" || true; done
python3 scripts/s15_index.py --mode "$mode" --tw "$tmp1" --ht "$tmp2" --out "$out" --lbdir data/lbcert --nmin 5000 --nmax 9999
rm -f "$tmp1" "$tmp2"
