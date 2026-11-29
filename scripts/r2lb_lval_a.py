#!/usr/bin/env python3
"""Certified non-vanishing of Lambda^(j)(E,1), implementation A (interval arithmetic, mpmath.iv).

Lambda(E,s) = N^{s/2} (2 pi)^{-s} Gamma(s) L(E,s), Lambda(s) = w Lambda(2-s).  With
F(t) = sum a_n exp(-2 pi n t / sqrt N) one has F(1/t) = w t^2 F(t) and
  Lambda^(j)(1) = (1 + w (-1)^j) sum_{n>=1} a_n I_j(c n),   c = 2 pi / sqrt N,
  I_j(x) = int_1^oo exp(-x t) (log t)^j dt
         = P_j(log x)/x - (-1)^j j! sum_{k>=0} (-x)^k / (k! (k+1)^{j+1}),
  P_j(L) = j! [eps^j] exp(-(gamma + L) eps + sum_{m>=2} (-1)^m zeta(m) eps^m / m).
Truncation (proved in the draft):
  n > M:  |sum| <= 2 j! c^{-(j+1)} M^{-j} exp(-c(M+1)) / (1 - exp(-c))   (|a_n| <= 2n,
          I_j(x) <= j! exp(-x) / x^{j+1});
  k > K:  <= j! A X^{K+1} / (K+1)! / (1 - X/(K+2)),  A = sum_{n<=M} |a_n|, X = cM.
The k-series is summed as sum_k (-c)^k/(k!(k+1)^{j+1}) S_k with exact integers
S_k = sum_{n<=M} a_n n^k.  All real quantities are mpmath.iv intervals (outward rounding);
zeta(3) by the alternating series (5/2) sum (-1)^{k+1}/(k^3 binom(2k,k)) with its remainder.

Input per isogeny class: curve 1 of the class (allbsd.00000-09999); PARI gives ellglobalred
(conductor and minimality check), ellrootno (w), ellan (a_n).  For w = +1, j = 0, 2, 4 are
tried, for w = -1, j = 1, 3, 5, until an interval excludes 0; j0 is the first such j.

Usage (from bsd-research/): python3 scripts/r2lb_lval_a.py WORKER NWORKERS [NMAX]
  -> data/r2lb/lval_a_<W>of<K>.csv (classes with N % NWORKERS == WORKER; .part until done)
"""
import csv, math, os, signal, sys, time
import cypari2
from mpmath import iv, mpf

ALLBSD = "data/external/ecdata/allbsd.00000-09999"
FIELDS = ["label", "conductor", "w", "minimal", "j0", "M", "K", "lo", "hi", "tried", "seconds"]
PREC = 220
EPS_BITS = 56


def setup():
    iv.prec = PREC
    pi = iv.pi
    g = iv.euler
    z2 = pi ** 2 / 6
    z4 = pi ** 4 / 90
    s = iv.mpf(0)
    t_next = None
    binom = 1
    for k in range(1, 161):
        binom = binom * (2 * k) * (2 * k - 1) // (k * k)
        term = iv.mpf(1) / (iv.mpf(k) ** 3 * binom)
        s = s + term if k % 2 else s - term
    k = 161
    binom = binom * (2 * k) * (2 * k - 1) // (k * k)
    rem = iv.mpf(1) / (iv.mpf(k) ** 3 * binom)
    z3 = iv.mpf(5) / 2 * (s + iv.mpf([-rem.b, rem.b]))
    e = [iv.mpf(1), iv.mpf(0), z2 / 2, -z3 / 3, z4 / 4 + z2 ** 2 / 8, None]
    return pi, g, e


def outward(x):
    lo = float(x.a); hi = float(x.b)
    return math.nextafter(lo, -math.inf), math.nextafter(hi, math.inf)


class LamA:
    def __init__(self):
        self.pi, self.gamma, self.e = setup()
        self.logs = [None]
        self.fact = [1]
        for i in range(1, 40):
            self.fact.append(self.fact[-1] * i)

    def logn(self, n):
        while len(self.logs) <= n:
            self.logs.append(iv.log(iv.mpf(len(self.logs))))
        return self.logs[n]

    def choose_M(self, N, j):
        c = 2 * math.pi / math.sqrt(N)
        M = 10
        while True:
            t = 2 * math.factorial(j) * c ** (-(j + 1)) * M ** (-j) * math.exp(-c * (M + 1)) / (1 - math.exp(-c))
            if t < 2.0 ** (-EPS_BITS - 4):
                return M
            M += 10

    def value(self, N, w, j, an):
        """Interval for Lambda^(j)(1); an[n-1] = a_n for n <= len(an)."""
        M = self.choose_M(N, j)
        assert len(an) >= M
        c = 2 * self.pi / iv.sqrt(iv.mpf(N))
        jf = self.fact[j]
        # tail n > M
        T1 = 2 * jf * c ** (-(j + 1)) * iv.mpf(M) ** (-j) * iv.exp(-c * (M + 1)) / (1 - iv.exp(-c))
        A = sum(abs(an[n - 1]) for n in range(1, M + 1))
        X = c * M
        Xf = float(X.b)
        # choose K
        K = int(2 * Xf) + 5
        while True:
            RK = jf * A * X ** (K + 1) / iv.mpf(math.factorial(K + 1)) / (1 - X / (K + 2))
            if float(RK.b) < 2.0 ** (-EPS_BITS - 4):
                break
            K += 5
        # part 1: sum_n a_n P_j(log(c n)) / (c n), with u_n = gamma + log c + log n
        beta = self.gamma + iv.log(c)
        U = [iv.mpf(0)] * (j + 1)
        for n in range(1, M + 1):
            a = an[n - 1]
            if a == 0:
                continue
            u = beta + self.logn(n)
            t = iv.mpf(a) / n
            for i in range(j + 1):
                U[i] = U[i] + t
                t = t * u
        part1 = iv.mpf(0)
        for i in range(j + 1):
            part1 = part1 + (iv.mpf(-1) ** i) / self.fact[i] * self.e[j - i] * U[i]
        part1 = part1 * jf / c
        # part 2: sum_k (-c)^k / (k! (k+1)^{j+1}) S_k
        pw = [1] * (M + 1)
        coef = iv.mpf(1)
        part2 = iv.mpf(0)
        for k in range(0, K + 1):
            if k:
                coef = coef * (-c) / k
                for n in range(1, M + 1):
                    pw[n] *= n
            S = sum(an[n - 1] * pw[n] for n in range(1, M + 1))
            if S:
                part2 = part2 + coef * S / (iv.mpf(k + 1) ** (j + 1))
        val = part1 - (-1) ** j * jf * part2
        err = T1 + RK
        val = val + iv.mpf([-err.b, err.b])
        return (1 + w * (-1) ** j) * val, M, K


def _alarm(*_):
    raise TimeoutError("item time limit")


signal.signal(signal.SIGALRM, _alarm)


def main():
    wk, nk = int(sys.argv[1]), int(sys.argv[2])
    nmax = int(sys.argv[3]) if len(sys.argv) > 3 else 9999
    outdir = os.environ.get("R2LB_OUT", "data/r2lb")
    os.makedirs(outdir, exist_ok=True)
    final = f"{outdir}/lval_a_{wk}of{nk}.csv"
    part = final + ".part"
    p = cypari2.Pari()
    p.allocatemem(64 * 10**6, 512 * 10**6)
    lam = LamA()
    done = set()
    if os.path.exists(part):
        done = {r["label"] for r in csv.DictReader(open(part))}
    new = not os.path.exists(part)
    todo = []
    for line in open(ALLBSD):
        f = line.split()
        N, c, num = int(f[0]), f[1], int(f[2])
        if num == 1 and N <= nmax and N % nk == wk:
            todo.append((N, f"{N}{c}1", f[3]))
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
                E = p.ellinit(p(a))
                gr = p.ellglobalred(E)
                NN = int(gr[0])
                minimal = int(gr[1][0] == 1)
                w = int(p.ellrootno(E))
                tried = []
                j0 = ""
                lo = hi = ""
                Ms = Ks = ""
                if NN == N:
                    for j in ((0, 2, 4) if w == 1 else (1, 3, 5)):
                        M = lam.choose_M(N, j)
                        an = [int(x) for x in p.ellan(E, M)]
                        v, Ms, Ks = lam.value(N, w, j, an)
                        l_, h_ = outward(v)
                        tried.append(f"{j}:[{l_!r},{h_!r}]")
                        if v.a > 0 or v.b < 0:
                            j0, lo, hi = j, repr(l_), repr(h_)
                            break
                wr.writerow({"label": lab, "conductor": N, "w": w, "minimal": minimal, "j0": j0,
                             "M": Ms, "K": Ks, "lo": lo, "hi": hi, "tried": " ".join(tried),
                             "seconds": f"{time.time() - t0:.2f}"})
            except Exception as ex:
                wr.writerow({**{"M": "", "K": "", "lo": "", "hi": "", "j0": "", "w": "", "minimal": ""}, "label": lab, "conductor": N, "tried": "error:" + type(ex).__name__ + ":" + str(ex)[:80].replace(",", " ").replace("\n", " "), "seconds": f"{time.time() - t0:.2f}"})
            finally:
                signal.alarm(0)
            fh.flush()
    rows = list(csv.DictReader(open(part)))
    if {r["label"] for r in rows} >= {t[1] for t in todo}:
        os.replace(part, final)
        print("shard complete", final, len(rows))


if __name__ == "__main__":
    main()
