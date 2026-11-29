#!/usr/bin/env python3
"""Exact decision of L(E,1) = 0 or != 0 by modular symbols, one isogeny class at a time.

L(E,s) depends only on the isogeny class of E. For a modular E/Q with newform f, Manin's
theorem gives L(E,1) = (rational number) * Omega^+, and L(E,1) = 0 if and only if the plus
modular symbol of f on the path {0, oo} vanishes. PARI/GP computes this symbol in exact
arithmetic: msfromell(E, 1) returns [M, x] with M = msinit(N, 2, 1), and
mseval(M, x, [0, oo]) is an exact rational. Each class is computed with its own call: the
vector form msfromell([E_1, E_2, ...], 1) returned symbols that disagree with the single-curve
calls in this PARI version (e.g. conductor 1070) and is not used.

For every isogeny class of conductor < 10^4 whose numerical analytic rank is 0, 2 or 3 we
record that rational (rank 1 is skipped: there the root number is -1, which forces L(E,1)=0).
  rank 0: symbol != 0  certifies L(E,1) != 0 exactly, hence r_an = 0.
  rank 2: symbol == 0  certifies L(E,1) = 0; root number +1 then gives L'(E,1) = 0.
  rank 3: symbol == 0  (automatic from the root number; recorded as a consistency check).

Usage: python3 scripts/modsym_classes.py WORKER NWORKERS [STACK_MB]   (repository root)
Resumable: classes already in data/modsym/c_WORKER.csv without error are skipped.
Merge with scripts/merge_modsym.py.
"""
import csv, os, sys
from collections import defaultdict
import cypari2

w, k = int(sys.argv[1]), int(sys.argv[2])
stack_mb = int(sys.argv[3]) if len(sys.argv) > 3 else 2800
p = cypari2.Pari()
p.allocatemem(256 * 10**6, stack_mb * 10**6)
p('default(datadir,"data/external/data")')
symbol = p('(E)->my(M,x);[M,x]=msfromell(E,1);mseval(M,x,[0,oo])')

classes = defaultdict(list)          # (N, class letters) -> rows
for r in csv.DictReader(open("data/bsd_verification.csv")):
    if r["status"] != "ok":
        continue
    lab = r["label"]; N = r["conductor"]
    cls = lab[len(N):].rstrip("0123456789")
    classes[(int(N), cls)].append(r)
byN = defaultdict(list)
for (N, cls), rs in classes.items():
    rs.sort(key=lambda r: int(r["label"][len(str(N)) + len(cls):]))
    if int(rs[0]["r_an"]) in (0, 2, 3):
        byN[N].append((cls, rs))
conds = sorted(byN)[w::k]

os.makedirs("data/modsym", exist_ok=True)
out = f"data/modsym/c_{w}.csv"
fields = ["conductor", "class", "representative", "curves_in_class", "r_an", "root_number",
          "symbol_0_oo_plus", "L1_vanishes_exactly"]
done = set()
if os.path.exists(out):
    done = {(int(r["conductor"]), r["class"]) for r in csv.DictReader(open(out))
            if not r["symbol_0_oo_plus"].startswith("error")}
new = not os.path.exists(out)
with open(out, "a", newline="") as fh:
    wr = csv.DictWriter(fh, fieldnames=fields)
    if new:
        wr.writeheader()
    for N in conds:
        todo = [(c, rs) for c, rs in byN[N] if (N, c) not in done]
        if not todo:
            continue
        for c, rs in todo:
            try:
                v = str(symbol(p.ellinit(rs[0]["ainvs"])))
            except Exception as exc:
                v = f"error: {str(exc)[:50]}"
            wr.writerow({"conductor": N, "class": c, "representative": rs[0]["label"],
                         "curves_in_class": len(rs), "r_an": rs[0]["r_an"],
                         "root_number": rs[0]["root_number"], "symbol_0_oo_plus": v,
                         "L1_vanishes_exactly": "" if v.startswith("error") else int(v == "0")})
        fh.flush()
