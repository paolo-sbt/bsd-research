#!/usr/bin/env bash
# fetch_data.sh - download the external inputs into data/external/ and check each against the
# SHA-256 recorded in data/MANIFEST.sha256 (the run fails on any mismatch). Run from repo root.
#  1. Cremona's elliptic-curve database packaged for PARI/GP (elldata). The URL is not
#     versioned upstream; the recorded hash pins the exact content used.
#  2. Cremona's independently computed BSD invariants, file allbsd.00000-09999, pinned commit.
set -eu
dst="data/external"
mkdir -p "$dst/ecdata"
u1="https://pari.math.u-bordeaux.fr/pub/pari/packages/elldata.tgz"
u2="https://raw.githubusercontent.com/JohnCremona/ecdata/6fedd3ab463a70e52061ebc0b04832ad19fd2e01/allbsd/allbsd.00000-09999"
[ -f "$dst/elldata.tgz" ] || curl -fsSL "$u1" -o "$dst/elldata.tgz"
[ -f "$dst/ecdata/allbsd.00000-09999" ] || curl -fsSL "$u2" -o "$dst/ecdata/allbsd.00000-09999"
status=0
while read -r h f _; do
  got="$(shasum -a 256 "data/$f" | awk '{print $1}')"
  if [ "$got" = "$h" ]; then echo "ok        $f"; else echo "MISMATCH  $f (got $got)"; status=1; fi
done < data/MANIFEST.sha256
[ "$status" -eq 0 ] || { echo "hash mismatch: inputs differ from those used in the paper" >&2; exit 1; }
( cd "$dst" && tar xzf elldata.tgz )
