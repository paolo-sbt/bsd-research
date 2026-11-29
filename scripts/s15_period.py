#!/usr/bin/env python3
"""s15_period.py - certified real period and area of the minimal model of curve 1, per class.

  python3 scripts/s15_period.py --shard K [--nshards 4] [--limit M] [--out DIR]
  run from bsd-research/ (or from the folder that contains it).

For each class of data/lbcert with 5000 <= N < 10000 and a certified j in {0,1}: the minimal model
y^2 + a1xy + a3y = x^3 + a2x^2 + a4x + a6 with Neron differential dx/(2y+a1x+a3). Put
f(x) = 4x^3 + b2x^2 + 2b4x + b6 (integer coefficients). Roots:
  real roots are located by exact rational sign changes of f at the ends of brackets of width 2^-150
  (three sign changes if disc > 0; one if disc < 0, then the real root is unique);
  all later steps use interval arithmetic with outward rounding (mpmath.iv, 70 digits).
Periods (checked against PARI on a sample before the run, see INPUTS_RUN.md):
  disc > 0, roots e1 > e2 > e3:  w1 = pi / AGM(sqrt(e1-e3), sqrt(e1-e2)),
                                 Im w2 = pi / AGM(sqrt(e1-e3), sqrt(e2-e3)),  Omega = 2 w1
  disc < 0, real root e1: a = 3 e1 + b2/4, b = sqrt(3 e1^2 + b2 e1/2 + b4/2),
                                 w1 = 2 pi / AGM(2 sqrt b, sqrt(2b+a)),
                                 Im w2 = pi / AGM(2 sqrt b, sqrt(2b-a)),  Omega = w1
  area = w1 * Im w2.
AGM enclosure: for positive a0, b0 the AGM lies between b_n and a_n for every n >= 0; the iteration
is carried out on intervals, so the enclosure is valid for every value in the starting intervals.
For r = 0 the interval for x = L(E,1)/Omega is Lambda(1) 2 pi / sqrt(N) / Omega with the exact
decimal interval for Lambda(1) of data/lbcert, and it is compared with the rational n0/den of
data/sel10k/sel10k_2part.csv and with all n/(ninf*M0*g). The comparison is made only when the descent row
(curve, ainvs, ninf) is the minimal model of curve 1 of the class (the same curve as this row);
otherwise pin = curve_mismatch. A pinned value n = 0 gives pin = zero_n.
Output period_K.csv, last line `#complete 5000 9999`; written as .part then renamed; resumable.
"""
import argparse, ast, csv, glob, os, signal, sys, time
from fractions import Fraction
import mpmath
from mpmath import iv, mp

NMIN, NMAX = 5000, 9999
iv.dps = 70
COLS = ["class", "N", "r", "ainvs_min", "disc_sign", "ncomp", "omega_lo", "omega_hi", "area_lo", "area_hi",
        "x_lo", "x_hi", "x_claim", "x_in", "den_bound", "n_cand", "pin", "status", "note"]


def read_csv(path):
    with open(path) as f:
        return list(csv.DictReader(l for l in f if not l.startswith("#")))


def ev_sign(coef, x):
    """exact sign of the integer polynomial coef[0]x^3+... at the rational x"""
    a, b, c, d = coef
    v = ((a * x + b) * x + c) * x + d
    return (v > 0) - (v < 0)


def bracket(coef, approx):
    """rational bracket [lo,hi] of width <= 2^-150 around approx with a sign change of f; None if none"""
    x = Fraction(approx)
    for k in (200, 150, 100, 60):
        w = Fraction(1, 2 ** k) * max(1, abs(x))
        lo, hi = x - w, x + w
        if ev_sign(coef, lo) * ev_sign(coef, hi) < 0:
            return lo, hi
    return None


def toiv(fr):
    return iv.mpf(fr.numerator) / iv.mpf(fr.denominator)


def ivagm(a, b):
    for _ in range(16):
        a, b = (a + b) / 2, iv.sqrt(a * b)
    lo = min(a.a, b.a)
    hi = max(a.b, b.b)
    return iv.mpf([lo, hi])


def hull(x):
    return x


def periods(av, disc):
    """returns (omega1, imw2, ncomp) as iv intervals for the minimal model with a-invariants av"""
    a1, a2, a3, a4, a6 = av
    b2 = a1 * a1 + 4 * a2
    b4 = 2 * a4 + a1 * a3
    b6 = a3 * a3 + 4 * a6
    coef = (4, b2, 2 * b4, b6)
    mp.dps = 120
    rts = mpmath.polyroots([4, b2, 2 * b4, b6], maxsteps=500, extraprec=400)
    real = sorted([r.real for r in rts if abs(r.imag) < mpmath.mpf(10) ** -60], reverse=True)
    iv.dps = 70
    if disc > 0:
        if len(real) != 3:
            raise ValueError("expected 3 real roots")
        br = [bracket(coef, Fraction(str(r))) for r in real]
        if any(x is None for x in br):
            raise ValueError("root bracket failed")
        e = [iv.mpf([toiv(lo).a, toiv(hi).b]) for lo, hi in br]
        for i in range(2):
            if not e[i].a > e[i + 1].b:
                raise ValueError("roots not separated")
        w1 = iv.pi / ivagm(iv.sqrt(e[0] - e[2]), iv.sqrt(e[0] - e[1]))
        imw2 = iv.pi / ivagm(iv.sqrt(e[0] - e[2]), iv.sqrt(e[1] - e[2]))
        return w1, imw2, 2
    if len(real) != 1:
        raise ValueError("expected 1 real root")
    br = bracket(coef, Fraction(str(real[0])))
    if br is None:
        raise ValueError("root bracket failed")
    e1 = iv.mpf([toiv(br[0]).a, toiv(br[1]).b])
    a = 3 * e1 + iv.mpf(b2) / 4
    bb = 3 * e1 * e1 + iv.mpf(b2) * e1 / 2 + iv.mpf(b4) / 2
    if not bb.a > 0:
        raise ValueError("b not positive")
    b = iv.sqrt(bb)
    t = 2 * b - a
    if not t.a > 0:
        raise ValueError("2b-a not positive")
    w1 = 2 * iv.pi / ivagm(2 * iv.sqrt(b), iv.sqrt(2 * b + a))
    imw2 = iv.pi / ivagm(2 * iv.sqrt(b), iv.sqrt(t))
    return w1, imw2, 1


def endpoint(x, which):
    """exact Fraction of the lower (0) or upper (1) endpoint of an mpmath.iv interval"""
    sign, man, exp, bc = x._mpi_[which]
    v = Fraction(int(man)) * (Fraction(2) ** int(exp))
    return -v if sign else v


def fmt(fr, up):
    """decimal string with 45 significant digits, rounded outward (up: ceiling, else floor)"""
    import decimal
    ctx = decimal.Context(prec=45, rounding=decimal.ROUND_CEILING if up else decimal.ROUND_FLOOR)
    return str(ctx.divide(decimal.Decimal(fr.numerator), decimal.Decimal(fr.denominator)))


def ratio_pin(xl, xh, den_bound):
    """integers n with n/den_bound inside [xl, xh] (Fractions); None if more than 1000"""
    import math
    nlo = math.ceil(xl * den_bound)
    nhi = math.floor(xh * den_bound)
    return list(range(nlo, nhi + 1)) if nhi - nlo < 1000 else None


class TO(Exception):
    pass


def main():
    if not os.path.isdir("bsd-research") and os.path.isdir("data/lbcert"):
        os.chdir("..")
    ap = argparse.ArgumentParser()
    ap.add_argument("--shard", type=int, required=True)
    ap.add_argument("--nshards", type=int, default=4)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--out", default="bsd-research/data/s15_inputs")
    ap.add_argument("--only", default="", help="comma separated class labels (tests only)")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    final = os.path.join(a.out, f"period_{a.shard}.csv")
    if os.path.exists(final) and not a.limit and not a.only:
        print("already complete")
        return
    sel = {r["class"]: r for r in read_csv("bsd-research/data/sel10k/sel10k_2part.csv")}
    rows = []
    for f in sorted(glob.glob("bsd-research/data/lbcert/lb_00[5-9]*.csv")):
        for r in read_csv(f):
            N = int(r["conductor"])
            if NMIN <= N <= NMAX and N % a.nshards == a.shard and r["certified_nonzero"] == "1" \
                    and r["status"] == "ok" and r["j"] in ("0", "1"):
                rows.append(r)
    rows.sort(key=lambda r: (int(r["conductor"]), len(r["class"]), r["class"]))
    if a.only:
        keep = set(a.only.split(","))
        rows = [r for r in rows if r["class"] in keep]
    if a.limit:
        rows = rows[:a.limit]
    part = final + ".part"
    done = set()
    if os.path.exists(part):
        done = {r["class"] for r in read_csv(part)}
    new = not os.path.exists(part)
    out = open(part, "a", newline="")
    w = csv.DictWriter(out, COLS)
    if new:
        w.writeheader()
    import cypari2
    pari = cypari2.Pari()
    pari.allocatemem(1 << 28, silent=True)
    signal.signal(signal.SIGALRM, lambda s, f: (_ for _ in ()).throw(TO()))
    t0 = time.time()
    n = 0
    for r in rows:
        c = r["class"]
        if c in done:
            continue
        N = int(r["conductor"])
        rk = int(r["j"])
        row = dict.fromkeys(COLS, "")
        row.update({"class": c, "N": N, "r": rk})
        try:
            signal.alarm(60)
            E = pari.ellinit(ast.literal_eval(r["ainvs"]))
            E = pari.ellinit(pari.ellminimalmodel(E))
            av = [int(E[i]) for i in range(5)]
            disc = int(E.disc())
            row["ainvs_min"] = str(av).replace(" ", "")
            row["disc_sign"] = 1 if disc > 0 else -1
            w1, imw2, nc = periods(av, disc)
            Om = w1 * nc
            row["ncomp"] = nc
            row["omega_lo"], row["omega_hi"] = fmt(endpoint(Om, 0), 0), fmt(endpoint(Om, 1), 1)
            ar = w1 * imw2
            row["area_lo"], row["area_hi"] = fmt(endpoint(ar, 0), 0), fmt(endpoint(ar, 1), 1)
            row["status"] = "ok"
            if rk == 0:
                lo_, hi_ = iv.mpf(r["lo"]), iv.mpf(r["hi"])      # exact decimals, enclosed
                lam = lo_ + (hi_ - lo_) * iv.mpf([0, 1])        # hull of [lo, hi]
                L = lam * 2 * iv.pi / iv.sqrt(N)
                x = L / Om
                row["x_lo"], row["x_hi"] = fmt(endpoint(x, 0), 0), fmt(endpoint(x, 1), 1)
                s = sel.get(c)
                # same curve: lbcert row, descent row and this period row all refer to the minimal
                # model of curve 1 of the class (never mix data of different curves)
                same = None
                if s:
                    try:
                        Es = pari.ellinit(ast.literal_eval(s["ainvs"]))
                        avs = [int(v) for v in pari.ellinit(pari.ellminimalmodel(Es))[:5]]
                        same = (r["curve"] == c + "1" and s["curve"] == c + "1" and avs == av
                                and int(s["ninf"]) == nc)
                    except Exception:
                        same = False
                if s and same is False:
                    row["pin"] = "curve_mismatch"
                    row["note"] = "descent row is not the minimal model of curve 1 of the class"
                elif s and s["status"] == "certified" and s["n0"] and s["den"]:
                    cl = Fraction(int(s["n0"]), int(s["den"]))
                    row["x_claim"] = f"{cl.numerator}/{cl.denominator}"
                    xl = Fraction(str(row["x_lo"]))
                    xh = Fraction(str(row["x_hi"]))
                    row["x_in"] = int(xl <= cl <= xh)
                    try:
                        db = int(s["ninf"]) * int(s["M0"]) * int(s["g"])
                    except Exception:
                        db = 0
                    if db > 0:
                        row["den_bound"] = db
                        cand = ratio_pin(xl, xh, db)
                        row["n_cand"] = "" if cand is None else len(cand)
                        if cand is None:
                            row["pin"] = "ambiguous"
                        elif not row["x_in"]:
                            row["pin"] = "mismatch"
                        elif len(cand) == 1 and cand[0] == 0:
                            row["pin"] = "zero_n"
                        elif len(cand) == 1 and Fraction(cand[0], db) == cl:
                            row["pin"] = "pinned"
                        elif len(cand) == 1:
                            row["pin"] = "mismatch"
                        elif any(Fraction(k, db) == cl for k in cand):
                            row["pin"] = "ambiguous"
                        else:
                            row["pin"] = "mismatch"
                    else:
                        row["pin"] = "no_den_bound"
                else:
                    row["pin"] = "no_claim"
            signal.alarm(0)
        except BaseException as e:
            signal.alarm(0)
            if isinstance(e, KeyboardInterrupt):
                raise
            row["status"] = "error"
            row["note"] = ("timeout" if isinstance(e, TO) else type(e).__name__ + ": " + str(e))[:100].replace("\n", " ")
        w.writerow(row)
        out.flush()
        n += 1
    out.close()
    if a.limit or a.only:
        print(f"test: {n} rows in {time.time()-t0:.1f}s ({part})")
        return
    with open(part, "a") as f:
        f.write(f"#complete {NMIN} {NMAX}\n")
    os.rename(part, final)
    print(f"shard {a.shard} complete: {n} rows, {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
