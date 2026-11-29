#!/usr/bin/env bash
# fetch_allbsd_blocks.sh - download Cremona's allbsd files for conductors 10000..499999 from the
# pinned ecdata commit into data/external/ecdata/ and record their SHA-256 in data/MANIFEST.sha256
# (a file already listed there must match; a new file is appended with the hash of the bytes
# downloaded). Public data only. Run from the repository root.
# Usage: scripts/fetch_allbsd_blocks.sh [NMIN NMAX]   (only the files covering that conductor range; default all)
set -eu
c=6fedd3ab463a70e52061ebc0b04832ad19fd2e01
dst=data/external/ecdata; mkdir -p "$dst"
lo=$(( ${1:-10000} / 10000 )); hi=$(( ${2:-499999} / 10000 ))
for k in $(seq "$lo" "$hi"); do
  a=$((k*10000)); f="allbsd.$(printf '%d' $a)-$(printf '%d' $((a+9999)))"
  [ -f "$dst/$f" ] || { curl -fsSL "https://raw.githubusercontent.com/JohnCremona/ecdata/$c/allbsd/$f" -o "$dst/$f.part" && mv "$dst/$f.part" "$dst/$f"; }
  h="$(shasum -a 256 "$dst/$f" | awk '{print $1}')"
  if grep -q "  external/ecdata/$f " data/MANIFEST.sha256; then
    grep -q "^$h  external/ecdata/$f " data/MANIFEST.sha256 || { echo "MISMATCH $f" >&2; exit 1; }
  else
    echo "$h  external/ecdata/$f  (https://raw.githubusercontent.com/JohnCremona/ecdata/$c/allbsd/$f)" >> data/MANIFEST.sha256
  fi
done
echo "allbsd blocks ok"
