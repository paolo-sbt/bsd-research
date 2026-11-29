#!/usr/bin/env python3
"""Merge of the certificates for the finite statement rank E(Q) >= r_an(E), N < 10^4.

Inputs (from bsd-research/, all complete files, no .part):
  data/r2lb/complete_*of*.csv   completeness of the table classes per level (r2lb_complete.py)
  data/r2lb/lval_a_*of*.csv     implementation A of Lambda^(j)(E,1)       (r2lb_lval_a.py)
  data/r2lb/lval_b_*of*.csv     implementation B                          (r2lb_lval_b.py)
  data/r2lb/points.csv          independent points                        (r2lb_points.py)
Per class (curve 1): conductor and minimal model (A), root numbers of A (ellrootno) and B
(functional equation) equal, j0 equal in A and B, the two enclosures of Lambda^(j0)(1)
overlap and exclude 0.  The class is outside the statement if j0 <= 1; otherwise it needs
k >= j0 points certified in points.csv.  Every level 1 <= N <= NMAX needs status ok.
Output: data/r2lb/summary.json and data/r2lb/failures.csv (labels without certificate).
Usage: python3 scripts/r2lb_merge.py [NMAX]
"""
import csv, glob, json, os, sys

ALLBSD = "data/external/ecdata/allbsd.00000-09999"


def rows(pattern):
    out = []
    for f in sorted(glob.glob(pattern)):
        if not f.endswith(".part"):
            out += list(csv.DictReader(open(f)))
    return out


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 9999
    d = os.environ.get("R2LB_OUT", "data/r2lb")
    classes = []
    for line in open(ALLBSD):
        f = line.split()
        if int(f[2]) == 1 and int(f[0]) <= nmax:
            classes.append((int(f[0]), f"{f[0]}{f[1]}1"))
    A = {r["label"]: r for r in rows(f"{d}/lval_a_*of*.csv")}
    Bv = {r["label"]: r for r in rows(f"{d}/lval_b_*of*.csv")}
    pts = {r["label"]: r for r in csv.DictReader(open(f"{d}/points.csv"))}
    comp = {int(r["N"]): r for r in rows(f"{d}/complete_*of*.csv")}
    fails = []
    stats = {"classes": len(classes), "outside_j0_le_1": 0, "certified_j0_ge_2": 0,
             "j0_counts": {}, "levels": nmax, "levels_ok": 0, "levels_fallback_mf": 0}
    for N in range(1, nmax + 1):
        r = comp.get(N)
        if r and r["status"] == "ok":
            stats["levels_ok"] += 1
            stats["levels_fallback_mf"] += r.get("method") == "mf"
        else:
            fails.append({"label": f"level {N}", "reason": "completeness: " + (r["status"] if r else "missing")})
    for N, lab in classes:
        a, b = A.get(lab), Bv.get(lab)
        if not a or not b:
            fails.append({"label": lab, "reason": "missing A or B row"}); continue
        why = []
        if int(a["conductor"]) != N or a["minimal"] != "1":
            why.append("conductor/minimality")
        if a["w"] != b["w"]:
            why.append(f"w A={a['w']} B={b['w']}")
        if a["j0"] == "" or b["j0"] == "" or a["j0"] != b["j0"]:
            why.append(f"j0 A={a['j0']} B={b['j0']}")
        else:
            lo = max(float(a["lo"]), float(b["lo"])); hi = min(float(a["hi"]), float(b["hi"]))
            if lo > hi:
                why.append("A and B enclosures disjoint")
            if not (float(a["lo"]) > 0 or float(a["hi"]) < 0) or not (float(b["lo"]) > 0 or float(b["hi"]) < 0):
                why.append("enclosure contains 0")
        if not why:
            j0 = int(a["j0"])
            stats["j0_counts"][j0] = stats["j0_counts"].get(j0, 0) + 1
            if j0 <= 1:
                stats["outside_j0_le_1"] += 1
            else:
                pr = pts.get(lab)
                if pr and pr["status"] == "ok" and int(pr["k"]) >= j0:
                    stats["certified_j0_ge_2"] += 1
                else:
                    why.append(f"j0={j0} but certified points k={pr['k'] if pr else 0}")
        if why:
            fails.append({"label": lab, "reason": "; ".join(why)})
    stats["failures"] = len(fails)
    stats["statement_certified"] = len(fails) == 0
    with open(f"{d}/failures.csv.part", "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=["label", "reason"]); wr.writeheader(); wr.writerows(fails)
    os.replace(f"{d}/failures.csv.part", f"{d}/failures.csv")
    with open(f"{d}/summary.json.part", "w") as fh:
        json.dump(stats, fh, indent=1)
    os.replace(f"{d}/summary.json.part", f"{d}/summary.json")
    print(json.dumps(stats))


if __name__ == "__main__":
    main()
