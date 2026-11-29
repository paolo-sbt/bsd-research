#!/bin/sh
# usage: sh bsd-research/scripts/twist2x_shard.sh SHARD   (from the session folder)
# SHARD = 17w0..17w3 or 19w0..19w3 (curve N, shard W of 4) or sum (summary of all blocks of both curves).
set -e
case $1 in
  17w[0-3]) sh bsd-research/scripts/twist2x_run.sh 17 ${1#17w} 4;;
  19w[0-3]) sh bsd-research/scripts/twist2x_run.sh 19 ${1#19w} 4;;
  sum) python3 bsd-research/scripts/twist2x_summary.py 17 19;;
  *) echo "unknown shard" >&2; exit 2;;
esac
