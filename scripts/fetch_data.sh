#!/usr/bin/env bash
# fetch_data.sh - download the public Cremona elliptic-curve database packaged for PARI/GP
# (elldata) into data/external/ and record its SHA-256 in data/MANIFEST.sha256.
# Run from the repository root.
set -eu
url="https://pari.math.u-bordeaux.fr/pub/pari/packages/elldata.tgz"
dst="data/external"
mkdir -p "$dst"
[ -f "$dst/elldata.tgz" ] || curl -fsSL "$url" -o "$dst/elldata.tgz"
( cd "$dst" && tar xzf elldata.tgz )
h="$(shasum -a 256 "$dst/elldata.tgz" | awk '{print $1}')"
grep -q "elldata.tgz" data/MANIFEST.sha256 2>/dev/null || echo "$h  external/elldata.tgz  ($url)" >> data/MANIFEST.sha256
echo "elldata sha256 $h"
# Cremona's independently computed BSD invariants (used by scripts/crosscheck_cremona.py)
c="6fedd3ab463a70e52061ebc0b04832ad19fd2e01"
u2="https://raw.githubusercontent.com/JohnCremona/ecdata/$c/allbsd/allbsd.00000-09999"
mkdir -p "$dst/ecdata"
[ -f "$dst/ecdata/allbsd.00000-09999" ] || curl -fsSL "$u2" -o "$dst/ecdata/allbsd.00000-09999"
h2="$(shasum -a 256 "$dst/ecdata/allbsd.00000-09999" | awk '{print $1}')"
grep -q "allbsd" data/MANIFEST.sha256 || echo "$h2  external/ecdata/allbsd.00000-09999  ($u2)" >> data/MANIFEST.sha256
echo "allbsd sha256 $h2"
