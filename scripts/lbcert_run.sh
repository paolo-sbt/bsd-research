#!/usr/bin/env bash
# lbcert_run.sh NFIRST NLAST OUTDIR - run scripts/lbcert.gp over conductors NFIRST..NLAST in
# blocks of 1000 conductors aligned to multiples of 1000 (stable keys, K10). Each block writes
# OUTDIR/lb_<a>_<b>.csv.part and renames it to .csv when complete (K17); a block whose .csv
# exists is skipped, so the run is resumable. One gp process at a time (no multiprocessing).
# Stack: PARI_STACK_MB or STACK_MB (default 512), capped at 3686 (K3).
# Run from the repository root (bsd-research).
set -euo pipefail
export PATH="/opt/homebrew/bin:$PATH"
first=$1; last=$2; out=$3
mkdir -p "$out"
stack=${PARI_STACK_MB:-${STACK_MB:-512}}
[ "$stack" -gt 3686 ] && stack=3686
a=$(( first / 1000 * 1000 ))
while [ "$a" -le "$last" ]; do
  b=$(( a + 999 ))
  lo=$(( a < first ? first : a )); hi=$(( b > last ? last : b ))
  f=$(printf "%s/lb_%06d_%06d.csv" "$out" "$lo" "$hi")
  if [ ! -s "$f" ]; then
    t0=$(date +%s)
    printf '\\r scripts/lbcert.gp\nlbc_run(%d, %d, "%s.part");\nquit;\n' "$lo" "$hi" "$f" \
      | gp -q -s "${stack}M" > "$f.log" 2>&1 || { echo "block $lo-$hi failed (see $f.log)"; exit 1; }
    [ -s "$f.part" ] || { echo "block $lo-$hi: no output"; exit 1; }
    if grep -v Warning "$f.log" | grep -q '\*\*\*' || [ "$(tail -n 1 "$f.part")" != "#complete $lo $hi" ]; then
      echo "block $lo-$hi incomplete or gp error (see $f.log)"; exit 1
    fi
    mv "$f.part" "$f"
    [ -s "$f.log" ] || rm -f "$f.log"
    echo "block $lo-$hi done in $(( $(date +%s) - t0 )) s, rows $(( $(wc -l < "$f") - 1 ))"
  fi
  a=$(( a + 1000 ))
done
echo "range $first-$last complete"
