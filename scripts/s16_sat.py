#!/usr/bin/env python3
"""s16_sat.py -- stage 1 of the saturation / height certificate for rank-1 classes (Lemmas DUP, LB, W, SAT).

For every class with r_an = 1 whose conductor lies in [FIRST, LAST] (rows of data/sel10k/sel10k_2part.csv,
curve 1 of the class, minimal equation) it produces, in interval arithmetic and exact arithmetic:
  * an enclosure [hhat_lo, hhat_hi] of the canonical height of the descent-table point G (Lemma DUP),
  * the indivisibility witnesses for all primes q < q0 and all G + t, t in T (Lemma W),
  * the complete list of rational points of small abscissa height and the test that every non-torsion
    point of it has height above tau (Lemmas LB, SAT(c)); sat_cert = 1 iff all of this succeeds, and then
    E(Q) = Z G + T and every non-torsion point has height at least lambda_lo = hhat_hi / q0^2 (variant B:
    for the points of E_0(Q), E(Q) points are bounded below by lambda_lo / c^2 inside the proof).
Variant B (points of E_0) is tried first for q0 in 53, 101, 211, 401, 809, 1601; variant A2 (all points,
Cremona-Prickett-Siksek constants) is the fallback.  Nothing here reads the index tables of the
Heegner step: this stage depends on the descent table only (stage 2 is s16_sat_merge.py).

Usage (from bsd-research):
  python3 scripts/s16_sat.py FIRST LAST OUT.csv          one block (conductors FIRST..LAST), OUT written as
                                                         OUT.part and renamed; last line "#complete FIRST LAST"
  python3 scripts/s16_sat.py --classes OUT.csv C1 C2 ...  the listed classes only
Environment: S16_CURVE_LIMIT (seconds per curve, default 120), STACK_MB (PARI stack, default 1000).
"""
import sys, os, csv, time, math, ast
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sel10k_cert as sc                      # rho_bounds, hhat_e0, interval setup (one thread)
from sel10k_cert import iv, mp, mpf, pari, GPF
from cysignals.alarm import alarm, cancel_alarm, AlarmInterrupt
from cysignals.signals import SignalError

pari('read("scripts/s16_sat.gp")')
F = {nm: pari(nm) for nm in ["s16_gt", "s16_wit", "s16_scan", "s16_loc"]}

QLIST = [53, 101, 211, 401, 809, 1601]
HMAX = 10 ** 6
LMAX = 10 ** 6
MMAX = 60
LIMIT = int(os.environ.get("S16_CURVE_LIMIT", "120"))
FORCE_A2 = bool(os.environ.get("S16_FORCE_A2"))      # test hook: skip variant B
COLS = ["class", "curve", "ainvs", "G", "ntors", "c", "cP", "mu_num", "mu_den", "beta0", "variant", "q0",
        "tau", "H", "npts", "n_checked", "wit_max_l", "sat_cert", "sat_fail", "lambda_lo", "hhat_lo",
        "hhat_hi", "ms", "G_src", "q_nowit"]


class Fail(Exception):
    pass


# ---------------------------------------------------------------- outward decimal output
def to_frac(x):
    s, m, e, _ = mpf(x)._mpf_
    f = Fraction(int(m)) * (Fraction(2) ** int(e))
    return -f if s else f


def dec(x, sig=36, up=False):
    """decimal string with sig significant digits, rounded up (up=True) or down: result >= x or <= x"""
    fr = to_frac(x)
    if fr == 0:
        return "0"
    a = abs(fr)
    e = len(str(a.numerator)) - len(str(a.denominator))
    while a >= Fraction(10) ** (e + 1):
        e += 1
    while a < Fraction(10) ** e:
        e -= 1
    k = sig - 1 - e
    n = a * (Fraction(10) ** k)
    away = (up and fr > 0) or ((not up) and fr < 0)
    ni = -((-n.numerator) // n.denominator) if away else n.numerator // n.denominator
    digs = str(ni)
    if k <= 0:
        body = digs + "0" * (-k)
    elif len(digs) > k:
        body = digs[:-k] + "." + digs[-k:]
    else:
        body = "0." + "0" * (k - len(digs)) + digs
    return ("-" if fr < 0 else "") + body


# ---------------------------------------------------------------- Kodaira constants (Table 1 of the CPS paper)
def a_cps(kod, c):
    """constant a_p for Kodaira code kod (PARI encoding) and Tamagawa number c; None if not in the table"""
    if c == 1:
        return Fraction(0)
    if kod > 4:                               # I_m, m = kod - 4
        m = kod - 4
        if m % 2 == 0 and c in (2, m):
            return Fraction(m, 4)
        if m % 2 == 1 and c == m:
            return Fraction(m * m - 1, 4 * m)
        return None
    if kod == 3 and c == 2:
        return Fraction(1, 2)
    if kod == 4 and c == 3:
        return Fraction(2, 3)
    if kod == -1 and c in (2, 4):
        return Fraction(1)
    if kod == -4 and c == 3:
        return Fraction(4, 3)
    if kod == -3 and c == 2:
        return Fraction(3, 2)
    if kod < -4:                              # I*_m, m = -kod - 4 > 0
        m = -kod - 4
        if c == 2:
            return Fraction(1)
        if c == 4:
            return Fraction(m + 4, 4)
    return None


# ---------------------------------------------------------------- one class
def xab(Q):
    x = pari(Q)[0]
    return int(pari.numerator(x)), int(pari.denominator(x))


def hhat_pt(E, N, bs, rmin, rmax, R, c, nsteps):
    """interval for hhat(R), R in E(Q) of infinite order, by Lemma DUP(iv)"""
    cP, Q = GPF["c_e0mult"](E, R, N, c)
    cP = int(cP)
    qa, qb = xab(Q)
    return sc.hhat_e0(bs, qa, qb, rmin, rmax, nsteps) / (cP * cP), cP


def process(row, G, G_src, out):
    """fill out (dict) for one class; raises Fail(code) on a certificate failure"""
    avec = row["ainvs"]
    E = pari.ellinit(pari(avec))
    gr = pari.ellglobalred(E)
    if str(gr[1]) != "[1, 0, 0, 0]":
        raise Fail("curve_mismatch")
    N = int(gr[0])
    if N != int(row["conductor"]):
        raise Fail("curve_mismatch")
    if int(pari.ellisoncurve(E, G)) != 1 or int(pari.ellorder(E, G)) != 0:
        raise Fail("point_not_infinite_order")
    nt = int(pari.elltors(E)[0])
    out["ntors"] = nt
    if nt != int(row["tors"]):
        raise Fail("tors_mismatch")
    bs = sc.bvals(E)
    gt = int(F["s16_gt"](E, N))
    if gt % nt != 0:
        raise Fail("gt_not_multiple_of_ntors")
    c = int(GPF["c_tamlcm"](E))
    out["c"] = c
    # step 2: mu, beta_0
    rmin, rmax = sc.rho_bounds(bs)
    out["mu_num"], out["mu_den"] = rmin.numerator, rmin.denominator
    mu = iv.mpf(rmin.numerator) / rmin.denominator
    beta0 = -iv.log(mu) / 3
    out["beta0"] = dec(beta0.b, 20, True)
    # step 3: height enclosure
    cP, Q = GPF["c_e0mult"](E, G, N, c)
    cP = int(cP)
    out["cP"] = cP
    qa, qb = xab(Q)
    hQ = sc.hhat_e0(bs, qa, qb, rmin, rmax, 60)
    hG = hQ / (cP * cP)
    hlo, hhi = hG.a, hG.b
    if not hlo > 0:
        raise Fail("height_enclosure_contains_0")
    out["hhat_lo"], out["hhat_hi"] = dec(hlo, 36, False), dec(hhi, 36, True)
    ratio = (hG.b / hG.a).b
    # step 4/5: choice of q0 and the indivisibility witnesses. q0 is taken from QLIST (variant B first,
    # then A2); if some prime q < q0 has no witness, q0 is lowered to the least such prime (Lemma SAT(c)
    # needs witnesses for the primes below q0 only) and the choice is repeated.
    lbad = F["s16_loc"](E)
    betac = [None]

    def beta_cps():
        if betac[0] is None:
            b_ = beta0
            for i in range(len(lbad)):
                p, kod, cp = int(lbad[i][0]), int(lbad[i][1]), int(lbad[i][2])
                a = a_cps(kod, cp)
                if a is None:
                    raise Fail("cps_table_case_%d_%d_%d" % (p, kod, cp))
                b_ = b_ + iv.mpf(a.numerator) / a.denominator * iv.log(iv.mpf(p))
            betac[0] = b_
        return betac[0]

    cap = QLIST[-1]
    while True:
        cands = [q for q in QLIST if q <= cap]
        if cap not in QLIST and cap >= 2:
            cands.append(cap)
        pick = None
        for qq in ([] if FORCE_A2 else cands):
            if not qq * qq > c * c * ratio:
                continue
            tau = iv.mpf(c * c) * hG / (qq * qq)
            if not hlo > tau.b:
                continue
            H = int(mp.floor(iv.exp(tau + beta0).b)) + 1
            if H <= HMAX:
                pick = (qq, "B", tau.b, beta0, H)
                break
        if pick is None:
            for qq in cands:
                if not qq * qq > ratio:
                    continue
                tau = hG / (qq * qq)
                if not hlo > tau.b:
                    continue
                bc = beta_cps()
                H = int(mp.floor(iv.exp(tau + bc).b)) + 1
                if H <= HMAX:
                    pick = (qq, "A2", tau.b, bc, H)
                    break
        if pick is None:
            raise Fail("H_too_large")
        q0, variant, tauU, bt, H = pick
        w = F["s16_wit"](E, G, q0, LMAX)
        out["wit_max_l"] = int(w[1])
        if int(w[0]) == 1:
            break
        cap = min(int(w[3][k][0]) for k in range(len(w[3])))
        out["q_nowit"] = cap
    out["beta0"] = dec(bt.b, 20, True)
    out["variant"], out["q0"], out["H"] = variant, q0, H
    out["tau"] = dec(tauU, 20, True)
    out["lambda_lo"] = dec((iv.mpf(hhi) / (q0 * q0)).a, 30, False)
    # step 6: complete scan
    # ellratpoints (and hyperellratpoints) of PARI 2.19.1 can crash when the bound equals the height of the
    # abscissa of a rational 2-torsion point; a larger bound only enlarges the list, so retry with H + 1.
    sc_ = None
    for dH in range(10):
        try:
            sc_ = F["s16_scan"](E, G, N, H + dH, gt, "B" if variant == "B" else "A", MMAX)
            break
        except SignalError:
            continue
    if sc_ is None:
        raise Fail("ratpoints_crash")
    out["H"] = H + dH
    out["npts"], out["n_checked"] = int(sc_[0]), int(sc_[1])
    bad = sc_[3]
    for i in range(len(bad)):
        R = bad[i]
        hR, _ = hhat_pt(E, N, bs, rmin, rmax, R, c, 40)
        if not hR.a > tauU:
            raise Fail("small_point")
    out["sat_cert"] = 1


def run_row(row):
    out = dict.fromkeys(COLS, "")
    out.update({"class": row["class"], "curve": row["curve"], "ainvs": row["ainvs"], "sat_cert": 0,
                "ms": 0})
    t0 = time.time()
    try:
        if row["status"] != "certified" or not row["point"] or row["curve"] != row["class"] + "1":
            raise Fail("curve_mismatch" if row["status"] == "certified" else "no_descent_row")
        G = pari(row["point"])
        out["G"], out["G_src"] = row["point"].replace(" ", ""), "table"
        try:
            alarm(LIMIT)
            try:
                process(row, G, "table", out)
            finally:
                cancel_alarm()
        except Fail as f:
            if str(f) not in ("divisible", "small_point"):
                raise
            # the table point is divisible (or no witness below the bound): try ellsaturation once
            alarm(LIMIT)
            try:
                E = pari.ellinit(pari(row["ainvs"]))
                W = pari.ellsaturation(E, pari("[%s]" % row["point"]), 1601)
                G2 = W[0]
            finally:
                cancel_alarm()
            out.update(dict.fromkeys(["q_nowit", "mu_num", "mu_den", "beta0", "variant", "q0", "tau", "H", "npts",
                                      "n_checked", "wit_max_l", "lambda_lo", "hhat_lo", "hhat_hi"], ""))
            out["G"], out["G_src"] = str(G2).replace(" ", ""), "ellsaturation"
            alarm(LIMIT)
            try:
                process(row, G2, "ellsaturation", out)
            finally:
                cancel_alarm()
    except Fail as f:
        out["sat_cert"], out["sat_fail"] = 0, str(f)
    except AlarmInterrupt:
        out["sat_cert"], out["sat_fail"] = 0, "timeout_%ds" % LIMIT
    except SignalError as ex:
        out["sat_cert"], out["sat_fail"] = 0, "error:signal"
    except Exception as ex:                                # recorded, never dropped
        out["sat_cert"], out["sat_fail"] = 0, ("error:" + repr(ex))[:120].replace(",", ";").replace("\n", " ")
    out["ms"] = int(1000 * (time.time() - t0))
    return out


def load_rows(sel="data/sel10k/sel10k_2part.csv"):
    rows = []
    for r in csv.DictReader(open(sel)):
        if r["r_an"] == "1" and 5000 <= int(r["conductor"]) < 10000:
            rows.append(r)
    return rows


def main():
    a = sys.argv[1:]
    if a and a[0] == "--classes":
        outp, cls = a[1], set(a[2:])
        rows = [r for r in load_rows() if r["class"] in cls]
        first = last = None
    else:
        first, last, outp = int(a[0]), int(a[1]), a[2]
        rows = [r for r in load_rows() if first <= int(r["conductor"]) <= last]
    rows.sort(key=lambda r: (int(r["conductor"]), r["class"]))
    tmp = outp + ".part"
    t00 = time.time()
    nok = 0
    with open(tmp, "w", newline="") as fh:
        wr = csv.DictWriter(fh, COLS)
        wr.writeheader()
        for i, r in enumerate(rows):
            o = run_row(r)
            nok += int(o["sat_cert"] == 1)
            wr.writerow(o)
            fh.flush()
            if (i + 1) % 50 == 0:
                print("progress %d/%d ok=%d elapsed=%.0fs" % (i + 1, len(rows), nok, time.time() - t00), flush=True)
        if first is not None:
            fh.write("#complete %d %d\n" % (first, last))
        else:
            fh.write("#complete\n")
    os.replace(tmp, outp)
    print("done rows=%d ok=%d elapsed=%.0fs" % (len(rows), nok, time.time() - t00), flush=True)


if __name__ == "__main__":
    main()
