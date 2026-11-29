#!/usr/bin/env python3
"""Certified non-vanishing of Lambda^(j)(E,1), implementation B (independent of A).

Independent of scripts/r2lb_lval_a.py in every input: no PARI and no mpmath.
  * a_n from point counts on the table model (a_p = p + 1 - #E~(F_p) for every p, valid on a
    minimal model, which the table model is; A checks minimality), a_{p^k} by the Hecke
    recursion (p good) or a_p^k (p | N), multiplicativity.
  * Root number w from the functional equation itself: F(1/t) = w t^2 F(t) with
    F(t) = sum a_n exp(-c n t), c = 2 pi / sqrt N, evaluated with error bounds at t = 5/4
    (then 11/10, 7/5): w = +1 is certified when F(1/t) + t^2 F(t) excludes 0, w = -1 when
    F(1/t) - t^2 F(t) excludes 0 (w is +1 or -1).
  * Ball arithmetic on integers at scale 2^-PREC (midpoint, radius; every operation rounds
    the radius up); pi by Machin's formula, log by the atanh series, Euler's gamma by
    Euler-Maclaurin with the first omitted Bernoulli term as remainder bound, zeta(3) by the
    alternating series (5/2) sum (-1)^{k+1} / (k^3 binom(2k,k)); every series remainder is
    added to the radius.
  * I_j(x) = int_1^oo exp(-x t)(log t)^j dt is evaluated separately for each n (not by power
    sums as in A): I_j(x) = P_j(log x)/x - (-1)^j j! sum_k (-x)^k/(k!(k+1)^{j+1}) + R,
    |R| <= j! x^{K+1}/(K+1)! / (1 - x/(K+2)).
  * Lambda^(j)(1) = (1 + w(-1)^j) [sum_{n<=M} a_n I_j(c n) + T], |T| <= 2 j! c^{-(j+1)} M^{-j}
    exp(-c(M+1)) / (1 - exp(-c)).

Usage (from bsd-research/): python3 scripts/r2lb_lval_b.py WORKER NWORKERS [NMAX]
  -> data/r2lb/lval_b_<W>of<K>.csv
"""
import csv, math, os, signal, sys, time
from fractions import Fraction
import numpy as np

ALLBSD = "data/external/ecdata/allbsd.00000-09999"
FIELDS = ["label", "conductor", "w", "w_t", "j0", "M", "lo", "hi", "tried", "seconds"]
P = 256
ONE = 1 << P


class B:
    __slots__ = ("m", "r")

    def __init__(self, m, r=0):
        self.m = m; self.r = r

    @staticmethod
    def i(n):
        return B(n << P, 0)

    @staticmethod
    def q(a, b):
        """Ball containing a/b (integers, b > 0)."""
        return B((a << P) // b, 1)

    def __add__(s, o):
        if isinstance(o, int):
            o = B.i(o)
        return B(s.m + o.m, s.r + o.r)

    __radd__ = __add__

    def __neg__(s):
        return B(-s.m, s.r)

    def __sub__(s, o):
        if isinstance(o, int):
            o = B.i(o)
        return B(s.m - o.m, s.r + o.r)

    def __mul__(s, o):
        if isinstance(o, int):
            return B(s.m * o, s.r * abs(o))
        m = s.m * o.m
        r = abs(s.m) * o.r + abs(o.m) * s.r + s.r * o.r
        return B(m >> P, (r >> P) + 2)

    __rmul__ = __mul__

    def div_int(s, n):
        if n < 0:
            return (-s).div_int(-n)
        return B(s.m // n, s.r // n + 2)

    def inv(s):
        lo_d, hi_d = s.m - s.r, s.m + s.r
        if lo_d <= 0:
            raise ValueError("inverse of a ball containing 0 or negative")
        lo = (ONE * ONE) // hi_d
        hi = -((-(ONE * ONE)) // lo_d)
        return B((lo + hi) // 2, (hi - lo) // 2 + 1)

    def __truediv__(s, o):
        if isinstance(o, int):
            return s.div_int(o)
        return s * o.inv()

    def lo(s):
        return Fraction(s.m - s.r, ONE)

    def hi(s):
        return Fraction(s.m + s.r, ONE)

    def excludes0(s):
        return s.m - s.r > 0 or s.m + s.r < 0

    def widen(s, err_num, err_den):
        """Add [-e, e] with e = err_num/err_den (non-negative rationals), rounded up."""
        return B(s.m, s.r + -((-(err_num << P)) // err_den) + 1)

    def widen_ball(s, e):
        return B(s.m, s.r + abs(e.m) + e.r)


def atan_inv(m, terms):
    """Ball for atan(1/m), m integer >= 2."""
    s = B.i(0)
    for k in range(terms):
        t = B.q(1, (2 * k + 1) * m ** (2 * k + 1))
        s = s + t if k % 2 == 0 else s - t
    return s.widen(1, (2 * terms + 1) * m ** (2 * terms + 1))


PI = atan_inv(5, 120) * 16 - atan_inv(239, 50) * 4


def atanh_ball(z, zmax_num, zmax_den, terms):
    """2*atanh(z) for a ball z with |z| <= zmax < 1; remainder bound added."""
    s = B.i(0)
    z2 = z * z
    t = z
    for k in range(terms):
        s = s + t.div_int(2 * k + 1)
        t = t * z2
    # remainder: sum_{k>=terms} |z|^{2k+1}/(2k+1) <= zmax^{2 terms+1}/((2terms+1)(1-zmax^2))
    num = zmax_num ** (2 * terms + 1) * zmax_den ** 2
    den = (2 * terms + 1) * zmax_den ** (2 * terms + 1) * (zmax_den ** 2 - zmax_num ** 2)
    return (s * 2).widen(2 * num, den)


LOG2 = atanh_ball(B.q(1, 3), 1, 3, 130)


def log_ball(x):
    """log of a positive ball."""
    lo_m = x.m - x.r
    if lo_m <= 0:
        raise ValueError("log of non-positive ball")
    e = x.m.bit_length() - 1 - P
    y = B(x.m >> e, (x.r >> e) + 2) if e >= 0 else B(x.m << -e, x.r << -e)
    # y in about [1, 2): z = (y-1)/(y+1) in [0, 1/3] up to the radius; use zmax = 2/5
    z = (y - 1) / (y + 1)
    assert abs(z.m) + z.r < (2 * ONE) // 5
    return atanh_ball(z, 2, 5, 110) + LOG2 * e


def bernoulli(nmax):
    Bn = [Fraction(1)]
    for m in range(1, nmax + 1):
        s = Fraction(0)
        for k in range(m):
            s += math.comb(m + 1, k) * Bn[k]
        Bn.append(-s / (m + 1))
    return Bn


def euler_gamma():
    n, mterms = 100, 30
    Bn = bernoulli(2 * mterms + 2)
    H = sum(Fraction(1, k) for k in range(1, n + 1))
    s = H - Fraction(1, 2 * n)
    for k in range(1, mterms + 1):
        s += Bn[2 * k] / (2 * k * n ** (2 * k))
    rem = abs(Bn[2 * mterms + 2]) / ((2 * mterms + 2) * n ** (2 * mterms + 2))
    g = B.q(s.numerator, s.denominator) - log_ball(B.i(n))
    return g.widen(rem.numerator, rem.denominator)


GAMMA = euler_gamma()


def zeta3():
    s = B.i(0)
    binom = 1
    K = 180
    for k in range(1, K + 1):
        binom = math.comb(2 * k, k)
        t = B.q(1, k ** 3 * binom)
        s = s + t if k % 2 else s - t
    s = s.widen(1, (K + 1) ** 3 * math.comb(2 * K + 2, K + 1))
    return (s * 5).div_int(2)


Z2 = PI * PI / 6
Z3 = zeta3()
Z4 = PI * PI * PI * PI / 90
ECOEF = [B.i(1), B.i(0), Z2.div_int(2), -(Z3.div_int(3)), Z4.div_int(4) + (Z2 * Z2).div_int(8)]


def exp_neg(y, terms=None):
    """exp(-y) for a ball 0 <= y <= 64 as 1/exp(y), exp(y) by the positive Taylor series."""
    ymax = Fraction(y.m + y.r, ONE)
    assert 0 <= ymax <= 64
    s = B.i(1); t = B.i(1)
    k = 0
    while True:
        k += 1
        t = t * y / k
        s = s + t
        # remainder sum_{i>k} ymax^i/i! <= ymax^{k+1}/(k+1)! * 2 once k+2 > 2 ymax
        if k + 2 > 2 * ymax:
            rem = 2 * ymax ** (k + 1) / math.factorial(k + 1)
            if rem < Fraction(1, 2 ** (P + 8)):
                s = s.widen(rem.numerator, rem.denominator)
                break
    return s.inv()


def a_list(ainvs, N, M):
    """a_n, n <= M, from point counts (numpy) on the given integral model."""
    a1, a2, a3, a4, a6 = ainvs
    spf = list(range(M + 1))
    for i in range(2, int(M ** 0.5) + 1):
        if spf[i] == i:
            for j in range(i * i, M + 1, i):
                if spf[j] == j:
                    spf[j] = i
    ap = {}
    for p in range(2, M + 1):
        if spf[p] != p:
            continue
        if p == 2:
            cnt = 1
            for x in range(2):
                for y in range(2):
                    if (y * y + a1 * x * y + a3 * y - (x ** 3 + a2 * x * x + a4 * x + a6)) % 2 == 0:
                        cnt += 1
        else:
            x = np.arange(p, dtype=np.int64)
            A1, A2, A3, A4, A6 = (c % p for c in ainvs)
            f = (((x + A2) * x % p + A4) * x % p + A6) % p
            l = (A1 * x + A3) % p
            D = (l * l + 4 * f) % p
            sq = np.zeros(p, dtype=np.int64)
            sq[(x * x) % p] = 1
            nz = D != 0
            cnt = 1 + int(np.count_nonzero(~nz)) + 2 * int(np.count_nonzero(sq[D] & nz))
        ap[p] = p + 1 - cnt
    an = [0] * (M + 1)
    an[1] = 1
    for n in range(2, M + 1):
        p = spf[n]; m = n; e = 0
        while m % p == 0:
            m //= p; e += 1
        q = n // m  # p^e
        if m > 1:
            an[n] = an[q] * an[m]
        elif e == 1:
            an[n] = ap[p]
        elif N % p == 0:
            an[n] = ap[p] ** e
        else:
            an[n] = ap[p] * an[n // p] - p * an[n // (p * p)]
    return an


def choose_M(N, j, scale=1.0):
    c = 2 * math.pi / math.sqrt(N) * scale
    M = 10
    while True:
        t = 2 * math.factorial(max(j, 0)) * c ** (-(j + 1)) * M ** (-j) * math.exp(-c * (M + 1)) / (1 - math.exp(-c))
        if t < 2.0 ** -64:
            return M
        M += 10


def root_number(an, N, c):
    for tn, td in ((5, 4), (11, 10), (7, 5)):
        t = Fraction(tn, td)
        Fv = {}
        for tt in (t, 1 / t):
            y = c * tt.numerator / tt.denominator
            q = exp_neg(y)
            M = choose_M(N, 0, float(tt))
            assert len(an) > M
            s = B.i(0); qn = B.i(1)
            for n in range(1, M + 1):
                qn = qn * q
                if an[n]:
                    s = s + qn * an[n]
            # tail: sum_{n>M} 2n q^n <= 2 (M+1) q^{M+1} / (1-q)^2
            qm = Fraction(q.m + q.r, ONE)
            tail = 2 * (M + 1) * qm ** (M + 1) / (1 - qm) ** 2
            Fv[tt] = s.widen(tail.numerator, tail.denominator)
        t2F = Fv[t] * t.numerator * t.numerator / (t.denominator * t.denominator)
        dplus = Fv[1 / t] - t2F    # zero if w = +1
        dminus = Fv[1 / t] + t2F   # zero if w = -1
        if dminus.excludes0() and not dplus.excludes0():
            return 1, f"{tn}/{td}"
        if dplus.excludes0() and not dminus.excludes0():
            return -1, f"{tn}/{td}"
    return 0, ""


LOGS = {}


def logn(n):
    if n not in LOGS:
        LOGS[n] = log_ball(B.i(n))
    return LOGS[n]


def lam_value(an, N, w, j, c, logc):
    M = choose_M(N, j)
    jf = math.factorial(j)
    total = B.i(0)
    if j == 0:
        # I_0(x) = exp(-x)/x: sum a_n q^n / (c n), q = exp(-c)
        q = exp_neg(c); qn = B.i(1); cinv = c.inv()
        for n in range(1, M + 1):
            qn = qn * q
            if an[n]:
                total = total + (qn * cinv).div_int(n) * an[n]
    elif j == 1:
        # power sums: I_1 = -(gamma + log x)/x + sum_k (-x)^k/(k!(k+1)^2)
        cinv = c.inv()
        for n in range(1, M + 1):
            if an[n]:
                total = total - ((GAMMA + logc + logn(n)) * cinv).div_int(n) * an[n]
        X = Fraction(c.m + c.r, ONE) * M
        A = sum(abs(an[n]) for n in range(1, M + 1))
        pw = [1] * (M + 1)
        Xb = c * M
        coef = B.i(1); k = 0; Mk = 1
        while True:
            # (-c)^k S_k / k! = (-X)^k/k! * (S_k / M^k), X = cM, S_k = sum a_n n^k
            S = sum(an[n] * pw[n] for n in range(1, M + 1))
            sgn = -1 if S < 0 else 1
            total = total + (coef * B.q(sgn * S, Mk) * sgn).div_int((k + 1) ** 2)
            k += 1
            Mk *= M
            coef = (coef * Xb).div_int(k) * (-1)
            for n in range(1, M + 1):
                pw[n] *= n
            if k + 1 > 2 * X and k * math.log(float(X)) - math.lgamma(k + 1) + math.log(2 * A) < -(P - 60) * math.log(2) - 2:
                rem = 2 * A * X ** k / math.factorial(k)
                total = total.widen(rem.numerator, rem.denominator)
                break
    for n in (range(1, M + 1) if j >= 2 else ()):
        if an[n] == 0:
            continue
        x = c * n
        u = GAMMA + logc + logn(n)
        # P_j(log x) = j! sum_i (-u)^i/i! e_{j-i}
        Pj = B.i(0); ui = B.i(1)
        for i in range(j + 1):
            Pj = Pj + (ui * ECOEF[j - i]).div_int(math.factorial(i)) * ((-1) ** i)
            ui = ui * u
        Pj = Pj * jf
        part1 = Pj / x
        # series sum_k (-x)^k / (k! (k+1)^{j+1})
        xmax = Fraction(x.m + x.r, ONE)
        s = B.i(0); t = B.i(1); k = 0
        while True:
            s = s + t.div_int((k + 1) ** (j + 1))
            k += 1
            t = (t * x).div_int(k) * (-1)
            if k + 1 > 2 * xmax:
                xf = float(xmax)
                if k * math.log(xf) - math.lgamma(k + 1) + math.log(2 * jf) < -(P - 60) * math.log(2) - 2:
                    rem = jf * xmax ** k / math.factorial(k) * 2
                    break
        Ij = part1 - s * (jf * (-1) ** j)
        Ij = Ij.widen(rem.numerator, rem.denominator)
        total = total + Ij * an[n]
    # tail n > M
    cm = Fraction(c.m - c.r, ONE)
    # 1 - exp(-c) >= c - c^2/2 (alternating series); exp(-c(M+1)) <= 1/(1 + c(M+1))^... use bound below
    one_minus = cm - cm * cm / 2
    y = cm * (M + 1)
    # exp(-y) <= 1 / sum_{i<=40} y^i/i!
    ssum = sum(y ** i / math.factorial(i) for i in range(41))
    T = Fraction(2 * jf) / cm ** (j + 1) / Fraction(M) ** j / ssum / one_minus
    total = total.widen(T.numerator, T.denominator)
    return total * (1 + w * (-1) ** j), M


def _alarm(*_):
    raise TimeoutError("item time limit")


signal.signal(signal.SIGALRM, _alarm)


def main():
    wk, nk = int(sys.argv[1]), int(sys.argv[2])
    nmax = int(sys.argv[3]) if len(sys.argv) > 3 else 9999
    outdir = os.environ.get("R2LB_OUT", "data/r2lb")
    os.makedirs(outdir, exist_ok=True)
    final = f"{outdir}/lval_b_{wk}of{nk}.csv"
    part = final + ".part"
    done = set()
    if os.path.exists(part):
        done = {r["label"] for r in csv.DictReader(open(part))}
    new = not os.path.exists(part)
    todo = []
    for line in open(ALLBSD):
        f = line.split()
        N, cl, num = int(f[0]), f[1], int(f[2])
        if num == 1 and N <= nmax and N % nk == wk:
            todo.append((N, f"{N}{cl}1", [int(t) for t in f[3].strip("[]").split(",")]))
    with open(part, "a", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=FIELDS)
        if new:
            wr.writeheader()
        for N, lab, a in todo:
            if lab in done:
                continue
            t0 = time.time()
            signal.alarm(900)
            try:
                sq = math.isqrt(N << (2 * P))
                sqrtN = B(sq, 1)
                c = (PI * 2) / sqrtN
                logc = log_ball(c)
                Mmax = max(choose_M(N, 0, 0.7), choose_M(N, 5)) + 10
                an = a_list(a, N, Mmax)
                w, wt = root_number(an, N, c)
                tried = []
                j0 = lo = hi = Ms = ""
                if w:
                    for j in ((0, 2, 4) if w == 1 else (1, 3)):
                        v, Ms = lam_value(an, N, w, j, c, logc)
                        tried.append(f"{j}:[{float(v.lo())!r},{float(v.hi())!r}]")
                        if v.excludes0():
                            j0 = j
                            lo = repr(math.nextafter(float(v.lo()), -math.inf))
                            hi = repr(math.nextafter(float(v.hi()), math.inf))
                            break
                wr.writerow({"label": lab, "conductor": N, "w": w, "w_t": wt, "j0": j0, "M": Ms,
                             "lo": lo, "hi": hi, "tried": " ".join(tried),
                             "seconds": f"{time.time() - t0:.2f}"})
            except Exception as ex:
                wr.writerow({**{"w": "", "w_t": "", "j0": "", "M": "", "lo": "", "hi": ""}, "label": lab, "conductor": N, "tried": "error:" + type(ex).__name__ + ":" + str(ex)[:80].replace(",", " ").replace("\n", " "), "seconds": f"{time.time() - t0:.2f}"})
            finally:
                signal.alarm(0)
            fh.flush()
    rows = list(csv.DictReader(open(part)))
    if {r["label"] for r in rows} >= {t[1] for t in todo}:
        os.replace(part, final)
        print("shard complete", final, len(rows))


if __name__ == "__main__":
    main()
