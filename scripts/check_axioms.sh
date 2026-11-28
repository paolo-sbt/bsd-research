#!/usr/bin/env bash
# check_axioms.sh - print the axioms used by every theorem of the Lean project and fail if
# any theorem depends on sorryAx. Run from the repository root.
set -eu
cd formal
f="AxiomsCheck.lean"
{
  echo "import BSDFormal"
  for t in BSDFormal.analyticOrder_unique BSDFormal.Δ_E11a1 BSDFormal.Δ_E11a3 BSDFormal.Δ_E37a1 \
           BSDFormal.Δ_E389a1 BSDFormal.Δ_E5077a1 BSDFormal.Δ_E571a1 BSDFormal.gen_E37a1 \
           BSDFormal.gens_E389a1 BSDFormal.gens_E5077a1; do
    echo "#print axioms $t"
  done
} > "$f"
out="$(lake env lean "$f" 2>&1)"; rm -f "$f"
echo "$out"
if echo "$out" | grep -q sorryAx; then echo "FAIL: sorry found"; exit 1; fi
echo "OK: no sorry"
