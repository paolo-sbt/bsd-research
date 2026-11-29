#!/usr/bin/env python3
"""s16_sat_merge.py -- stage 2 of the saturation certificate: join the stage-1 block files with the index rows.

  python3 scripts/s16_sat_merge.py [--strict] [--sat-dir data/s16_sat] [--index data/s15_inputs/index_all.csv]
                                   [--sel data/sel10k/sel10k_2part.csv] [--out data/s16_sat/sat_all.csv]

Reads data/s16_sat/sat_<lo>_<hi>.csv (stage 1), the descent table, and, when it exists and ends with a
"#complete" line, the index table (one row per class and discriminant D: Q_lo, Q_hi, hwin_lo, hwin_hi, q1_*).
Without the index table the stage-2 columns are "pending". Writes OUT (class level) and OUT with suffix _D.csv
(one row per class and D), each as .part then renamed. Runs in seconds; nothing here needs a PARI process.

For a row with sat_cert = 1 and a usable D (index status ok, j_D = 0, D <= -7, gcd(D, 2N) = 1):
  constant  C = Q_D hhat(G) is recovered from the index row as [Q_lo hwin_hi, Q_hi hwin_lo] (the interval product the
            index step formed before dividing by its height window), so it does not depend on that window;
  J_Q       = [C_lo / hhat_hi, C_hi / hhat_lo] (exact rationals);
  k_pin     = k iff J_Q contains exactly one point of U1 u U2 (U1 = {k^2/4}, U2 = {k^2/8}) and it is k^2/4;
              else empty with k_fail in {none, ambiguous, u2};
  theta_excl= 1 iff sat_cert = 1, J_Q is certified and contains no point of U2 (implied by k_pin);
  j_pin     = the integer j with j/g in J_q (index column q1_num, q1_pin = pinned);
  S_an      = k^2 g #T^2 / (2 j prod c_q) exact, as num/den; it must agree for all usable D with k_pin and j_pin;
  p2_rule   = P2r1 iff: R-SAME (stage 1 and the index step), (G1)-(G4) as in the index rows, sat_cert = 1,
              k_pin and j_pin for at least one usable D, S_an equal for all of them, cubic_certified = 1, r1 = r2 = 1,
              ord_2 S_an = s.  Otherwise p2_rule is empty and p2_why gives the first failing certificate; "anomaly"
              is written only when every certificate holds and S_an disagrees between D, or ord_2 S_an < 0 or is
              odd with s even, or ord_2 S_an != s.
Class-level k_pin and j_pin are those of the first usable D (smallest |D|) with both pinned; k_list and j_list give
all "D:value" pairs.
"""
import argparse, csv, glob, math, os, sys
from fractions import Fraction

COLS = ["class", "curve", "ainvs", "G", "ntors", "c", "cP", "variant", "q0", "q_nowit", "H", "sat_cert", "sat_fail",
        "lambda_lo", "hhat_lo", "hhat_hi", "k_pin", "k_list", "k_fail", "j_pin", "j_list", "S_an_exact", "theta_excl",
        "ord2_San", "p2_rule", "p2_why", "n_usable_D"]
DCOLS = ["class", "D", "J_Q_lo", "J_Q_hi", "n_U1", "n_U2", "k", "k_fail", "j", "q1_pin", "S_an_exact"]
STAGE2 = ["k_pin", "S_an_exact", "theta_excl", "j_pin", "ord2_San", "p2_rule"]


def rd(path):
    with open(path) as f:
        return list(csv.DictReader(l for l in f if not l.startswith("#")))


def complete(path):
    with open(path) as f:
        last = ""
        for l in f:
            last = l
    return last.startswith("#complete")


def count_sq(lo, hi, scale):
    """integers k >= 1 with k^2 / scale in [lo, hi]"""
    a = lo * scale
    b = hi * scale
    k = max(1, math.isqrt(int(a)) - 1)
    out = []
    while Fraction(k * k) <= b and len(out) < 100:
        if Fraction(k * k) >= a:
            out.append(k)
        k += 1
    return out


def val2(fr):
    n, d, v = fr.numerator, fr.denominator, 0
    while n % 2 == 0:
        n //= 2; v += 1
    while d % 2 == 0:
        d //= 2; v -= 1
    return v


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--sat-dir", default="data/s16_sat")
    ap.add_argument("--index", default="data/s15_inputs/index_all.csv")
    ap.add_argument("--sel", default="data/sel10k/sel10k_2part.csv")
    ap.add_argument("--out", default="data/s16_sat/sat_all.csv")
    a = ap.parse_args()
    files = sorted(glob.glob(os.path.join(a.sat_dir, "sat_[0-9]*_[0-9]*.csv")))
    if a.strict and len(files) != 20:
        print("stage 1 blocks present: %d of 20" % len(files)); sys.exit(1)
    sat = []
    for f in files:
        if not complete(f):
            print("incomplete block", f); sys.exit(1)
        sat += rd(f)
    sel = {r["class"]: r for r in rd(a.sel)}
    have_idx = os.path.exists(a.index) and complete(a.index)
    idx = {}
    if have_idx:
        for r in rd(a.index):
            idx.setdefault(r["class"], []).append(r)
    out, dout = [], []
    for s in sat:
        o = {k: s.get(k, "") for k in COLS}
        cl = s["class"]
        if s["sat_cert"] != "1":
            o.update(k_fail="no_sat", p2_why="no_sat:" + s["sat_fail"], theta_excl=0)
            for k in ("k_pin", "S_an_exact", "j_pin", "ord2_San"):
                o[k] = ""
            o["p2_rule"] = ""
            out.append(o); continue
        if not have_idx:
            for k in STAGE2:
                o[k] = "pending"
            out.append(o); continue
        d = sel.get(cl)
        h_lo, h_hi = Fraction(s["hhat_lo"]), Fraction(s["hhat_hi"])
        pairs = []                       # (D, k, j)
        usable = 0
        any_theta = 0
        for r in sorted(idx.get(cl, []), key=lambda r: -int(r["D"])):
            D, N = int(r["D"]), int(r["N"] or 0)
            dr = {k: "" for k in DCOLS}
            dr.update({"class": cl, "D": D, "q1_pin": r["q1_pin"]})
            if r["status"] != "ok" or r["j_D"] != "0" or D > -7 or math.gcd(D, 2 * N) != 1 or not r["Q_lo"]:
                dr["k_fail"] = "not_usable:" + r["status"]
                dout.append(dr); continue
            usable += 1
            Clo = Fraction(r["Q_lo"]) * Fraction(r["hwin_hi"])
            Chi = Fraction(r["Q_hi"]) * Fraction(r["hwin_lo"])
            Jlo, Jhi = Clo / h_hi, Chi / h_lo
            u1, u2 = count_sq(Jlo, Jhi, 4), count_sq(Jlo, Jhi, 8)
            dr.update({"J_Q_lo": "%.20g" % float(Jlo), "J_Q_hi": "%.20g" % float(Jhi), "n_U1": len(u1), "n_U2": len(u2)})
            k = None
            if len(u1) + len(u2) == 1 and len(u1) == 1:
                k = u1[0]; dr["k"] = k
                any_theta = 1
            else:
                dr["k_fail"] = "none" if not (u1 or u2) else ("u2" if len(u1) + len(u2) == 1 else "ambiguous")
            j = r["q1_num"] if r["q1_pin"] == "pinned" else ""
            dr["j"] = j
            if k is not None and j != "":
                pairs.append((D, k, int(j), int(r["q1_g"])))
            dout.append(dr)
        o["n_usable_D"] = usable
        o["theta_excl"] = any_theta
        if not pairs:
            o.update(k_fail="no_pair", p2_why="no_pair", k_pin="", j_pin="", S_an_exact="", ord2_San="", p2_rule="")
            out.append(o); continue
        o["k_pin"], o["j_pin"] = pairs[0][1], pairs[0][2]
        o["k_list"] = ";".join("%d:%d" % (D, k) for D, k, j, g in pairs)
        o["j_list"] = ";".join("%d:%d" % (D, j) for D, k, j, g in pairs)
        gt, nt, tam = int(d["g"]), int(s["ntors"]), int(d["tam"])
        Ss = {Fraction(k * k * g * nt * nt, 2 * j * tam) for D, k, j, g in pairs}
        gs_ok = all(g == gt for D, k, j, g in pairs)
        why = ""
        if not gs_ok:
            why = "g_mismatch"
        elif d["cubic_certified"] != "1":
            why = "cubic_not_certified"
        elif d["r1"] != "1" or d["r2"] != "1":
            why = "r2_ne_1"
        S1 = min(Ss)
        o["S_an_exact"] = "%d/%d" % (S1.numerator, S1.denominator) if len(Ss) == 1 else ""
        if why:
            o.update(ord2_San=val2(S1) if len(Ss) == 1 else "", p2_rule="", p2_why=why)
        else:
            sv = int(d["s"])
            if len(Ss) > 1:
                o.update(ord2_San="", p2_rule="anomaly", p2_why="S_an_differs_between_D")
            else:
                v = val2(S1)
                o["ord2_San"] = v
                if v < 0 or (sv % 2 == 0 and v % 2 == 1) or v != sv:
                    o.update(p2_rule="anomaly", p2_why="ord2_San=%d,s=%d" % (v, sv))
                else:
                    o.update(p2_rule="P2r1", p2_why="")
        out.append(o)
    miss = [c for c in STAGE2 if True]
    for path, cols, rows in ((a.out, COLS, out), (a.out[:-4] + "_D.csv", DCOLS, dout)):
        with open(path + ".part", "w", newline="") as f:
            w = csv.DictWriter(f, cols)
            w.writeheader(); w.writerows(rows)
            f.write("#complete\n")
        os.replace(path + ".part", path)
    n1 = sum(r["sat_cert"] == "1" for r in out)
    print("classes %d sat_cert=1 %d index=%s P2r1 %d anomaly %d" % (len(out), n1, "yes" if have_idx else "pending",
          sum(r["p2_rule"] == "P2r1" for r in out), sum(r["p2_rule"] == "anomaly" for r in out)))


if __name__ == "__main__":
    main()
