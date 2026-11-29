#!/usr/bin/env python3
"""s15_p2.py - the 2-part of BSD for rank 0 classes, 5000 <= N < 10000 (rule P2r0).

  python3 scripts/s15_p2.py [--out FILE] [--period-dir DIR] [--limit M]
  run from bsd-research/ or from the folder that contains it. One thread, no multiprocessing.

For every class of data/lbcert with a certified rank j in {0,1} (the scope of s15_coverage.py) it
writes one row of data/s15_inputs/p2_r0.csv (.part, then renamed; last line `#complete 5000 9999`).

Rule P2r0 (rank 0, p = 2) closes the class at p = 2 iff all of the following hold:
  1. r_an = 0 (certified interval of data/lbcert, root number +1);
  2. period row pin = pinned (data/s15_inputs/period_*.csv): exactly one integer n has
     n/(ninf M0 g) inside the interval for x = L(E,1)/Omega, and it equals n0/den of the 2-descent
     table; here n is recomputed from x_lo, x_hi and den_bound of the period row;
  3. the 2-descent row (data/sel10k/sel10k_2part.csv) is exact: PARI ellrank returns [r1, r2, s, L]
     with C = dim Sel^2 = T + R + S and r2 = C - T - s (T = rank of E[2](Q)); so the 2-Selmer group
     is torsion only (C = T) iff r2 + s = 0; the fields of the cubic factors of the 2-division
     polynomial are certified (cubic_certified = 1);
  4. ord_2 S_an = 0 with S_an = x #T^2 / prod c_q, x = n/(ninf M0 g), exact rationals; #T and
     prod c_q are recomputed with PARI for curve 1 and must agree with the table.
  0. (checked first) same curve: the lbcert row, the descent row (`ainvs` of sel10k_2part.csv) and the
     period row (`ainvs_min`) all refer to the minimal model of Cremona curve 1 of the class (their
     `curve` fields are class + "1", the minimal models of the a-invariants agree, and ninf is the one
     of the sign of the discriminant of that model); n_inf, M0, g, #T, prod c_q are then those of
     that curve. Otherwise reason curve_mismatch.
  5. n != 0.
Rule P2r0e (Lemma S2(e)): the same conditions 0, 2, 3 (certified fields), 5 with r1 = r2 = 0 and s > 0
  (Cassels pairing), closing iff ord_2 S_an = s.
Rows that fail get code E-P2 and a reason:
  r1_open     rank 1 class (no rank 1 2-part lemma)
  nodescent   no descent row, descent row not certified/not ok, or table disagrees with PARI
  nopin       no pinned period for the class
  sel_gt      2-Selmer bound beyond torsion is positive (r2 + s > 0)
  curve_mismatch  descent, period and lbcert rows are not all the minimal model of curve 1
  zero_n      the pinned n is 0
  san_ne_s    r2 = 0, s > 0 but ord_2 S_an != s (Lemma S2(e) does not close the pair)
  anomaly     descent exact (r2 + s = 0) but ord_2 S_an != 0 (contradicts BSD, Lemma S2(d)); never closed
Columns: class,N,r,pin,n,den_bound,x,T,cprod,r1,r2,s,cubic_certified,sel_bound,ord2_San,rule,code,reason
The gap label of a closing row is S2LEM (lemma file under referee): rows are `conditional` in
s15_coverage.py until S2LEM is listed in data/s15_inputs/accepted_gaps.txt.
"""
import argparse, ast, csv, glob, os, sys, time
from fractions import Fraction
import math

NMIN, NMAX = 5000, 9999
COLS = ["class", "N", "r", "pin", "n", "den_bound", "x", "T", "cprod", "r1", "r2", "s", "cubic_certified",
        "sel_bound", "ord2_San", "rule", "code", "reason"]


def read_csv(path):
    if not os.path.exists(path):
        return []
    with open(path) as f:
        return list(csv.DictReader(l for l in f if not l.startswith("#")))


def val2(n):
    n = abs(int(n))
    v = 0
    while n and n % 2 == 0:
        n //= 2
        v += 1
    return v


def pinned_n(per, db):
    """the unique integer n with n/db inside [x_lo, x_hi] (exact decimals); None if not unique"""
    xl, xh = Fraction(per["x_lo"]), Fraction(per["x_hi"])
    lo, hi = math.ceil(xl * db), math.floor(xh * db)
    return lo if lo == hi else None


def main():
    if not os.path.isdir("bsd-research") and os.path.isdir("data/lbcert"):
        os.chdir("..")
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="bsd-research/data/s15_inputs/p2_r0.csv")
    ap.add_argument("--period-dir", default="bsd-research/data/s15_inputs")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--only", default="", help="comma separated class labels (tests only)")
    a = ap.parse_args()
    import cypari2
    pari = cypari2.Pari()
    pari.allocatemem(1 << 28, silent=True)
    pari("default(nbthreads,1)")
    sel = {r["class"]: r for r in read_csv("bsd-research/data/sel10k/sel10k_2part.csv")}
    per = {}
    for f in sorted(glob.glob(os.path.join(a.period_dir, "period_*.csv"))):
        for r in read_csv(f):
            per[r["class"]] = r
    lb = {}
    for f in sorted(glob.glob("bsd-research/data/lbcert/lb_*.csv")):
        for r in read_csv(f):
            N = int(r["conductor"])
            if NMIN <= N <= NMAX and r["certified_nonzero"] == "1" and r["status"] == "ok" \
                    and r["j"] in ("0", "1"):
                lb[r["class"]] = r

    def key(c):
        return (int("".join(ch for ch in c if ch.isdigit())), len(c), c)
    classes = sorted(lb, key=key)
    if a.only:
        classes = [c for c in classes if c in set(a.only.split(","))]
    if a.limit:
        classes = classes[:a.limit]
    out_dir = os.path.dirname(a.out)
    os.makedirs(out_dir, exist_ok=True)
    part = a.out + ".part"
    t0 = time.time()
    cnt = {}
    with open(part, "w", newline="") as f:
        w = csv.DictWriter(f, COLS)
        w.writeheader()
        for c in classes:
            N, r = int(lb[c]["conductor"]), int(lb[c]["j"])
            row = dict.fromkeys(COLS, "")
            row.update({"class": c, "N": N, "r": r, "rule": "", "code": "E-P2"})
            s = sel.get(c)
            pr = per.get(c)
            row["pin"] = pr["pin"] if pr else ""
            if r == 1:
                row["reason"] = "r1_open"
            elif not s or s["status"] != "certified" or s["cubic_certified"] != "1" or s["r_an"] != "0":
                row["reason"] = "nodescent"
            elif pr and pr["pin"] == "curve_mismatch":
                row["reason"] = "curve_mismatch"
            elif not pr or pr["status"] != "ok" or pr["pin"] != "pinned":
                row["reason"] = "nopin"
            else:
                try:
                    E = pari.ellinit(ast.literal_eval(s["ainvs"]))
                    Em = pari.ellinit(pari.ellminimalmodel(E))
                    av_sel = [int(Em[i]) for i in range(5)]
                    Elb = pari.ellinit(ast.literal_eval(lb[c]["ainvs"]))
                    Elb = pari.ellinit(pari.ellminimalmodel(Elb))
                    av_lb = [int(Elb[i]) for i in range(5)]
                    av_per = [int(v) for v in ast.literal_eval(pr["ainvs_min"])]
                    E = Em
                    ninf = 2 if int(pari.sign(E.disc())) > 0 else 1
                    if not (s["curve"] == c + "1" and lb[c]["curve"] == c + "1" and av_sel == av_lb == av_per
                            and ninf == int(s["ninf"]) == int(pr["ncomp"])):
                        raise ValueError("curve_mismatch")
                    T = int(pari.elltors(E)[0])
                    cprod = int(pari.ellglobalred(E)[2])
                    db = ninf * int(s["M0"]) * int(s["g"])
                    n = pinned_n(pr, db)
                    r1, r2, sv = int(s["r1"]), int(s["r2"]), int(s["s"])
                    row.update({"r1": r1, "r2": r2, "s": sv, "cubic_certified": 1, "T": T,
                                "cprod": cprod, "den_bound": db, "sel_bound": r2 + sv})
                    if T != int(s["tors"]) or cprod != int(s["tam"]) or db != int(pr["den_bound"] or 0) \
                            or n is None or Fraction(n, db) != Fraction(int(s["n0"]), int(s["den"])):
                        row["reason"] = "nodescent"
                    elif n == 0:
                        row.update({"n": 0, "reason": "zero_n"})
                    else:
                        x = Fraction(n, db)
                        San = x * T * T / cprod
                        v2 = val2(San.numerator) - val2(San.denominator)
                        row.update({"n": n, "x": f"{x.numerator}/{x.denominator}", "ord2_San": v2})
                        if r1 != 0 or r2 != 0:
                            row["reason"] = "sel_gt"
                        elif sv > 0:
                            # Lemma S2(e): R = 0, C = t + s, Sha[2^inf] = (Z/2)^s (Cassels pairing, s = dim
                            # Sha[2]/2Sha[4]); BSD(E0, 2) iff ord_2 S_an = s
                            if v2 == sv:
                                row.update({"rule": "P2r0e", "code": "", "reason": ""})
                            else:
                                row["reason"] = "san_ne_s"
                        elif v2 != 0:
                            row["reason"] = "anomaly"
                        else:
                            row.update({"rule": "P2r0", "code": "", "reason": ""})
                except Exception as e:
                    row["reason"] = "curve_mismatch" if str(e) == "curve_mismatch" else "nodescent"
            w.writerow(row)
            k = row["rule"] or (row["code"] + ":" + row["reason"])
            cnt[k] = cnt.get(k, 0) + 1
        f.write(f"#complete {NMIN} {NMAX}\n")
    os.rename(part, a.out)
    print(f"p2_r0: {len(classes)} classes, {time.time() - t0:.1f}s")
    print("by result:", dict(sorted(cnt.items())))


if __name__ == "__main__":
    main()
