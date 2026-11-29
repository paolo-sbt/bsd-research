#!/usr/bin/env bash
# r2lb_certs.sh - per-class certificates for conductors N < 10^4 (run from bsd-research/):
#   independent points (r2lb_points.py), Lambda^(j)(E,1) by implementation A
#   (r2lb_lval_a.py) and implementation B (r2lb_lval_b.py).  Single process at a time,
#   resumable (A and B keep .part files), outputs in data/r2lb/.
# Usage: scripts/r2lb_certs.sh [NMAX]
set -euo pipefail
NMAX="${1:-9999}"
python3 scripts/r2lb_points.py "$NMAX"
python3 scripts/r2lb_lval_a.py 0 1 "$NMAX"
python3 scripts/r2lb_lval_b.py 0 1 "$NMAX"
echo "r2lb_certs done"
