#!/usr/bin/env bash
# s15_index_run.sh MODE FIRST LAST OUTDIR W K - run scripts/s15_index.gp (MODE r1: rank-1 classes, rows
# tw_*/ht_*; MODE c10: rank-0 classes with an odd additive prime, rows tc_*/hc_*) over blocks of 250
# conductors aligned to multiples of 250 (stable keys); this worker takes blocks with
# (block index mod K) == W. Each block writes .part files and renames them when complete; blocks whose
# files exist are skipped (resumable). One gp process, one thread. Stack: PARI_STACK_MB or STACK_MB
# (default 1500), capped at 3686. Run from the repository root (bsd-research).
set -euo pipefail
export PATH="/opt/homebrew/bin:$PATH"
mode=$1; first=$2; last=$3; out=$4; w=${5:-0}; k=${6:-1}
case "$mode" in r1) p1=tw; p2=ht; fn=ix_run;; c10) p1=tc; p2=hc; fn=ix_run0;; *) echo "mode r1|c10"; exit 2;; esac
mkdir -p "$out"
stack=${PARI_STACK_MB:-${STACK_MB:-1500}}
[ "$stack" -gt 3686 ] && stack=3686
a=$(( first / 250 * 250 ))
while [ "$a" -le "$last" ]; do
  b=$(( a + 249 ))
  if [ -n "${STOP_AFTER_EPOCH:-}" ] && [ "$(date +%s)" -ge "$STOP_AFTER_EPOCH" ]; then echo "stop: deadline reached before block $a"; break; fi
  if [ $(( (a / 250) % k )) -eq "$w" ]; then
    lo=$(( a < first ? first : a )); hi=$(( b > last ? last : b ))
    f1=$(printf "%s/%s_%06d_%06d.csv" "$out" "$p1" "$lo" "$hi")
    f2=$(printf "%s/%s_%06d_%06d.csv" "$out" "$p2" "$lo" "$hi")
    if [ ! -s "$f1" ] || [ ! -s "$f2" ]; then
      t0=$(date +%s)
      printf '\\r scripts/s15_index.gp\n%s(%d, %d, "%s.part", "%s.part");\nquit;\n' "$fn" "$lo" "$hi" "$f1" "$f2" \
        | gp -q -s "${stack}M" > "$f1.log" 2>&1 || { echo "block $lo-$hi failed (see $f1.log)"; exit 1; }
      for f in "$f1" "$f2"; do
        [ -s "$f.part" ] || { echo "block $lo-$hi: no output"; exit 1; }
        [ "$(tail -n 1 "$f.part")" = "#complete $lo $hi" ] || { echo "block $lo-$hi incomplete (see $f1.log)"; exit 1; }
      done
      if grep -v Warning "$f1.log" | grep -q '\*\*\*'; then echo "block $lo-$hi gp error (see $f1.log)"; exit 1; fi
      mv "$f1.part" "$f1"; mv "$f2.part" "$f2"
      [ -s "$f1.log" ] || rm -f "$f1.log"
      echo "block $lo-$hi done in $(( $(date +%s) - t0 )) s"
    fi
  fi
  a=$(( a + 250 ))
done
echo "range $first-$last worker $w/$k complete"
