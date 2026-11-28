#!/usr/bin/env python3
"""Exact determination of the vanishing of L(E,1) by modular symbols.

For E/Q modular of conductor N with newform f, L(E,1) is a nonzero rational multiple of the
real period exactly when the plus modular symbol {0, oo}^+ of f is nonzero (Manin). PARI/GP's
msfromell(E, 1) computes the plus symbol attached to E in exact arithmetic (msinit(N, 2)),
and mseval(M, x, [0, oo]) evaluates it on the path from 0 to oo, giving an exact rational.

For curves with numerically determined analytic rank r_an >= 2 the root number is +1 (r_an=2)
or -1 (r_an=3), so the exact statements obtained are:
  r_an = 2:  L(E,1) = 0 exactly; L'(E,1) = 0 by the functional equation (root number +1).
  r_an = 3:  L(E,1) = 0 by the functional equation; L'(E,1) = 0 is NOT decided here.
Together with the (numerical) non-vanishing of L''(E,1), resp. L'''(E,1), this upgrades the
analytic rank of rank-2 curves from a threshold test to: r_an = 2 provided L''(E,1) != 0,
where the latter is a numerical value far from 0.

Usage: python3 scripts/modsym_check.py WORKER NWORKERS     (repository root)
Writes data/modsym/part_WORKER.csv; scripts/merge_modsym.py combines them.
"""
import csv, os, sys
import cypari2

w, k = int(sys.argv[1]), int(sys.argv[2])
p = cypari2.Pari()
p.allocatemem(256 * 10**6, 2500 * 10**6)
p('default(datadir,"data/external/data")')
sym = p('(E)->my(M,x);[M,x]=msfromell(E,1);mseval(M,x,[0,oo])')
rows = [r for r in csv.DictReader(open("data/bsd_verification.csv")) if r["status"] == "ok" and int(r["r_an"]) >= 2]
conds = sorted({int(r["conductor"]) for r in rows})
mine = set(conds[w::k])
os.makedirs("data/modsym", exist_ok=True)
out = f"data/modsym/part_{w}.csv"
done = set()
if os.path.exists(out):
    done = {r["label"] for r in csv.DictReader(open(out))}
new = not os.path.exists(out)
with open(out, "a", newline="") as fh:
    wr = csv.DictWriter(fh, fieldnames=["label", "conductor", "r_an", "root_number", "symbol_0_oo_plus", "L1_vanishes_exactly"])
    if new:
        wr.writeheader()
    for r in rows:
        if int(r["conductor"]) not in mine or r["label"] in done:
            continue
        try:
            v = sym(p.ellinit(r["ainvs"]))
            wr.writerow({"label": r["label"], "conductor": r["conductor"], "r_an": r["r_an"],
                         "root_number": r["root_number"], "symbol_0_oo_plus": str(v),
                         "L1_vanishes_exactly": int(v == 0)})
        except Exception as exc:
            wr.writerow({"label": r["label"], "conductor": r["conductor"], "r_an": r["r_an"],
                         "root_number": r["root_number"], "symbol_0_oo_plus": f"error: {str(exc)[:60]}",
                         "L1_vanishes_exactly": ""})
        fh.flush()
