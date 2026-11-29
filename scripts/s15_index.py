#!/usr/bin/env python3
"""s15_index.py - certified Heegner index intervals from interval inputs (M1, M3, M4).

  python3 scripts/s15_index.py --tw T.csv --ht H.csv --out index.csv [--nmin 5000 --nmax 9999]

Inputs (all produced by interval code):
  data/lbcert/lb_*.csv   interval [lo, hi] for Lambda'(E,1) (class with j = 1)
  PERIOD                  area interval of the minimal model (scripts/s15_period.py, this run computes it again)
  T.csv                   interval for Lambda(E^D,1), conductor N D^2 (scripts/s15_index.gp)
  H.csv                   proved window for the canonical height of the generator (scripts/s15_index.gp)
Formula (normalisation of scripts/heegner_index.gp; Lambda(s) = N^(s/2) (2 pi)^-s Gamma(s) L(E,s)):
  L'(E,1) = Lambda'(1) 2 pi / sqrt N,  L(E^D,1) = Lambda_D(1) 2 pi / (|D| sqrt N),
  Q_D = L'(E,1) L(E^D,1) sqrt|D| / (4 area h(G)) = pi^2 Lambda' Lambda_D / (N sqrt|D| area h(G))   (= I^2).
Every factor is an interval; the result is an interval for Q_D.
Twist datum (rank 1 mode; Lemma R1a): q_1 = sqrt|D| L(E^D,1)/Omega_2 = pi Lambda_D Omega_E / (sqrt(|D| N) area)
with Omega_E = n_inf w1 and Omega_2 = 2 area/Omega_E (Lemma N); g q_1 is an integer (M0 = 1 for curve 1, Lemma
GZ1(e)), where g is the integer of the descent table (data/sel10k/sel10k_2part.csv), used only if that row is the
minimal model of curve 1 of the class (same a-invariants as the period computation, same n_inf); otherwise
q1_pin = curve_mismatch. q1_cand lists the integers j with j/g in the q_1 interval, q1_pin = pinned when there is
exactly one (q1_num = j, q1_g = g), no_g when g is unavailable. Q_D = m^2 with 2m an integer (Lemma GZ1 of
proof/s15/LEMMAS_S15.md), so the candidates are the integers k >= 1 with k^2/4 in the interval (k = 2m); they are
listed in I_cand; pin = pinned when there is exactly one, and then I = k = 2 x index. Only odd primes are read
downstream (ord_p k = ord_p of the index for odd p). Nothing is rounded to an integer without this list.
"""
import argparse, ast, csv, glob, math, os, sys
from fractions import Fraction
from mpmath import iv, mp
iv.dps = 60
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s15_period as sp

COLS = ["class", "N", "D", "j_D", "Q_lo", "Q_hi", "I_cand", "pin", "I", "hwin_lo", "hwin_hi", "sat_below",
        "sat_index", "status", "q1_lo", "q1_hi", "q1_g", "q1_cand", "q1_pin", "q1_num"]


def read_csv(path):
    with open(path) as f:
        return list(csv.DictReader(l for l in f if not l.startswith("#")))


def ivd(s):
    return iv.mpf(s)


def hull(a, b):
    return iv.mpf([min(sp.endpoint(a, 0), sp.endpoint(b, 0)) if False else 0, 0]) if False else a


def interval_from(lo, hi):
    l, h = ivd(lo), ivd(hi)
    return l + (h - l) * iv.mpf([0, 1])


def q_interval(N, D, lam1, lamD, area, h):
    return iv.pi ** 2 * lam1 * lamD / (N * iv.sqrt(abs(D)) * area * h)


def cands(qlo, qhi, scale=1):
    """integers n >= 1 with (n/scale)^2 in [qlo, qhi]; scale 2 allows the power-of-2 normalisation
    ambiguity of the twisted formula (only odd primes are used downstream: ord_p(n) = ord_p(index))"""
    out = []
    k = max(1, int(math.floor(math.sqrt(float(qlo)) * scale)) - 1)
    while (k / scale) ** 2 <= qhi * (1 + 1e-12) and len(out) < 50:
        if qlo * (1 - 1e-12) <= (k / scale) ** 2 <= qhi * (1 + 1e-12):
            out.append(k)
        k += 1
    return out


def main():
    start = os.getcwd()
    moved = not os.path.isdir("bsd-research") and os.path.isdir("data/lbcert")
    if moved:
        os.chdir("..")
    ap = argparse.ArgumentParser()
    ap.add_argument("--tw", required=True)
    ap.add_argument("--ht", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--nmin", type=int, default=5000)
    ap.add_argument("--nmax", type=int, default=9999)
    ap.add_argument("--lbdir", default="bsd-research/data/lbcert")
    ap.add_argument("--mode", default="r1", choices=["r1", "c10"])
    ap.add_argument("--sel", default="bsd-research/data/sel10k/sel10k_2part.csv")
    a = ap.parse_args()
    if moved:
        for k in ("tw", "ht", "out", "lbdir"):
            v = getattr(a, k)
            if v and not os.path.isabs(v) and not v.startswith("bsd-research/"):
                setattr(a, k, os.path.relpath(os.path.join(start, v)))
    sel = {r["class"]: r for r in read_csv(a.sel)} if os.path.exists(a.sel) else {}
    lb = {}
    for f in glob.glob(os.path.join(a.lbdir, "lb_*.csv")):
        for r in read_csv(f):
            if a.nmin <= int(r["conductor"]) <= a.nmax and r["status"] == "ok" and r["j"] == ("1" if a.mode == "r1" else "0") \
                    and r["certified_nonzero"] == "1":
                lb[r["class"]] = r
    if a.mode == "r1":
        ht = {r["class"]: r for r in read_csv(a.ht)}
        hkey = lambda r: r["class"]
    else:
        ht = {(r["class"], r["D"]): r for r in read_csv(a.ht)}
        hkey = lambda r: (r["class"], r["D"])
    jwant = "0" if a.mode == "r1" else "1"
    import cypari2
    pari = cypari2.Pari()
    pari.allocatemem(1 << 27, silent=True)
    rows = []
    areas, gcache = {}, {}
    for r in read_csv(a.tw):
        c = r["class"]
        out = dict.fromkeys(COLS, "")
        out.update({"class": c, "D": r["D"], "j_D": r["j_D"]})
        if c not in lb or hkey(r) not in ht:
            continue
        L, H = lb[c], ht[hkey(r)]
        N = int(L["conductor"])
        out["N"] = N
        if r["status"] != "ok" or r["j_D"] != jwant:
            out["status"] = r["status"] if r["status"] != "ok" else "twist interval has j_D=%s, wanted %s" % (r["j_D"], jwant)
            rows.append(out)
            continue
        if H["status"] != "ok":
            out["status"] = "height row: " + H["status"]
            rows.append(out)
            continue
        if c not in areas:
            E = pari.ellinit(ast.literal_eval(L["ainvs"]))
            E = pari.ellinit(pari.ellminimalmodel(E))
            av = [int(E[i]) for i in range(5)]
            w1, imw2, nc = sp.periods(av, int(E.disc()))
            areas[c] = (w1 * imw2, w1 * nc)
            # descent row: usable only if it is the minimal model of curve 1 of this class
            gv = None
            s = sel.get(c)
            if s is None or s["status"] != "certified":
                gv = "no_g"
            else:
                try:
                    Es = pari.ellinit(ast.literal_eval(s["ainvs"]))
                    Es = pari.ellinit(pari.ellminimalmodel(Es))
                    avs = [int(Es[i]) for i in range(5)]
                    if L["curve"] == c + "1" and s["curve"] == c + "1" and avs == av and int(s["ninf"]) == nc \
                            and int(s["g"]) > 0:
                        gv = int(s["g"])
                    else:
                        gv = "curve_mismatch"
                except Exception:
                    gv = "curve_mismatch"
            gcache[c] = gv
        D = int(r["D"])
        lam1 = interval_from(L["lo"], L["hi"])
        lamD = interval_from(r["lo"], r["hi"])
        h = interval_from(H["win_lo"], H["win_hi"])
        if h.a <= 0:
            out["status"] = "height window contains 0"
            rows.append(out)
            continue
        area, omE = areas[c]
        Q = q_interval(N, D, lam1, lamD, area, h)
        if a.mode == "r1":
            gv = gcache[c]
            if isinstance(gv, int):
                q1 = iv.pi * lamD * omE / (iv.sqrt(abs(D) * N) * area)
                q1l, q1h = sp.endpoint(q1, 0), sp.endpoint(q1, 1)
                out["q1_lo"], out["q1_hi"] = sp.fmt(q1l, 0), sp.fmt(q1h, 1)
                lo_j, hi_j = math.ceil(q1l * gv), math.floor(q1h * gv)
                jc = list(range(lo_j, hi_j + 1)) if hi_j - lo_j < 1000 else []
                out["q1_g"], out["q1_cand"] = gv, " ".join(map(str, jc[:20]))
                if len(jc) == 1 and jc[0] > 0:
                    out["q1_pin"], out["q1_num"] = "pinned", jc[0]
                else:
                    out["q1_pin"] = "ambiguous" if len(jc) > 1 else "no_integer_in_interval"
            else:
                out["q1_pin"] = gv
        ql, qh = sp.endpoint(Q, 0), sp.endpoint(Q, 1)
        out["Q_lo"], out["Q_hi"] = sp.fmt(ql, 0), sp.fmt(qh, 1)
        out["hwin_lo"], out["hwin_hi"] = H["win_lo"], H["win_hi"]
        out["sat_below"], out["sat_index"] = H["sat_below"], H["sat_index"]
        cl = cands(float(ql), float(qh), 2)
        out["I_cand"] = " ".join(map(str, cl))
        if len(cl) == 1:
            out["pin"], out["I"] = "pinned", cl[0]
        elif not cl:
            out["pin"] = "no_square_in_interval"
        else:
            out["pin"] = "ambiguous"
        out["status"] = "ok"
        rows.append(out)
    with open(a.out + ".part", "w", newline="") as f:
        w = csv.DictWriter(f, COLS)
        w.writeheader()
        w.writerows(rows)
        f.write(f"#complete {a.nmin} {a.nmax}\n")
    os.rename(a.out + ".part", a.out)
    print(len(rows), "rows")


if __name__ == "__main__":
    main()
