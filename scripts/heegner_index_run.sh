#!/usr/bin/env bash
# heegner_index_run.sh NFIRST NLAST OUTDIR W K - run scripts/heegner_index.gp over blocks of 250
# conductors aligned to multiples of 250 (stable keys); this worker takes blocks with
# (block index mod K) == W. Each block writes OUTDIR/hg_<a>_<b>.csv.part and renames it to .csv
# when complete; existing .csv blocks are skipped (resumable). One gp process, one thread.
# Stack: PARI_STACK_MB or STACK_MB (default 1500), capped at 3686. Run from the repository root.
set -euo pipefail
export PATH="/opt/homebrew/bin:$PATH"
first=$1; last=$2; out=$3; w=${4:-0}; k=${5:-1}
mkdir -p "$out"
stack=${PARI_STACK_MB:-${STACK_MB:-1500}}
[ "$stack" -gt 3686 ] && stack=3686
a=$(( first / 250 * 250 ))
while [ "$a" -le "$last" ]; do
  b=$(( a + 249 ))
  if [ $(( (a / 250) % k )) -eq "$w" ]; then
    lo=$(( a < first ? first : a )); hi=$(( b > last ? last : b ))
    f=$(printf "%s/hg_%06d_%06d.csv" "$out" "$lo" "$hi")
    if [ ! -s "$f" ]; then
      t0=$(date +%s)
      printf '\\r scripts/heegner_index.gp\nhg_run(%d, %d, "%s.part");\nquit;\n' "$lo" "$hi" "$f" \
        | gp -q -s "${stack}M" > "$f.log" 2>&1 || { echo "block $lo-$hi failed (see $f.log)"; exit 1; }
      [ -s "$f.part" ] || { echo "block $lo-$hi: no output"; exit 1; }
      if grep -v Warning "$f.log" | grep -q '\*\*\*' || [ "$(tail -n 1 "$f.part")" != "#complete $lo $hi" ]; then
        echo "block $lo-$hi incomplete or gp error (see $f.log)"; exit 1
      fi
      mv "$f.part" "$f"
      [ -s "$f.log" ] || rm -f "$f.log"
      echo "block $lo-$hi done in $(( $(date +%s) - t0 )) s, rows $(( $(wc -l < "$f") - 2 ))"
    fi
  fi
  a=$(( a + 250 ))
done
echo "range $first-$last worker $w/$k complete"
