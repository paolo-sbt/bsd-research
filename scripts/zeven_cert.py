#!/usr/bin/env python3
"""Certified sign of Lambda_E^(R)(1) for the curves of conductor <= 9999 with r_hi >= 2.

Notation.  N = conductor, c = 2 pi / sqrt(N), F(y) = sum_{n>=1} a_n exp(-c n y) = f(iy/sqrt N),
Lambda_E(s) = N^{s/2} (2 pi)^{-s} Gamma(s) L(E,s) = int_0^oo F(y) y^{s-1} dy, F(1/y) = w y^2 F(y).
Then for k >= 0:
    Lambda_E^(k)(1) = (1 + w (-1)^k) sum_{n>=1} a_n G_k(c n),
    G_k(x) = int_1^oo exp(-x y) (log y)^k dy.
Evaluation of G_k (no special constants are taken from any library):
    G_k(x) = (1/x) sum_{i<=k} binom(k,i) g_i (-log x)^{k-i} - B_k(x),
    g_i = int_0^oo exp(-t) (log t)^i dt,
    B_k(x) = int_0^1 exp(-x y) (log y)^k dy = (-1)^k k! sum_{j>=0} (-x)^j / (j! (j+1)^{k+1}).
The constants g_i are enclosed by evaluating this identity at x0 = 100 and using
0 <= G_i(x0) <= i! exp(-x0) / x0^{i+1}.
Truncations (all bounds are evaluated in interval arithmetic and added to the result):
    n > M : |sum| <= 2 k! c^{-(k+1)} (M+1)^{-k} exp(-c(M+1)) / (1 - exp(-c))
            (from |a_n| <= d(n) sqrt(n) <= 2n and 0 <= G_k(x) <= k! exp(-x) / x^{k+1});
    j > J : |sum| <= k! A X^{J+1} / (J+1)! / (1 - X/(J+2)),  A = sum_{n<=M} |a_n|, X = c M.
The j-series is summed as sum_j (-c)^j / (j! (j+1)^{k+1}) S_j with the exact integers
S_j = sum_{n<=M} a_n n^j.
Root-number certificate (used for 5077a1 and the rows with r_lo < r_hi): with
S0(t) = int_t^oo F(y) dy = sum_n a_n exp(-c n t) / (c n), one has Lambda_E(1) = S0(t) + w S0(1/t)
for every t > 0; hence w = -1 forces S0(6/5) = S0(5/6), and w = +1 forces
2 S0(1) = S0(6/5) + S0(5/6).  Tail: |sum_{n>M} a_n exp(-c n t)/(c n)| <= (2/c) exp(-c t (M+1)) /
(1 - exp(-c t)).

Modes per curve (input rows of data/sweep/, every row with r_hi >= 2):
    pos : r_lo = r_hi = R >= 2.  Certify V = 2 sum a_n G_R(c n) > 0.  For R = 3 also certify
          that w = +1 is impossible (D+ = 2 S0(1) - S0(6/5) - S0(5/6) != 0).
    nonvan : r_lo < r_hi.  Certify w = +1 (D- = S0(6/5) - S0(5/6) != 0) and
          Lambda_E(1) = 2 S0(1) != 0, i.e. r_an = 0.
Cross-checks recorded but not used by the certificate: PARI ellrootno, ellanalyticrank,
and the enclosures of g_1, g_2, g_3 against PARI's Euler constant and zeta values.

Usage (from bsd-research/):
    python3 scripts/zeven_cert.py WORKER NWORKERS [NMAX]
        -> data/zeven/cert_<W>of<K>.csv (rows with N % NWORKERS == WORKER; .part until done)
    python3 scripts/zeven_cert.py --constants   -> data/zeven/gconst.txt
    python3 scripts/zeven_cert.py --summary     -> data/zeven/summary.json, failures.csv
    python3 scripts/zeven_cert.py --labels L1,L2,...   (direct test, prints rows, writes nothing)
"""
import csv, glob, math, os, sys, time
import cypari2
from mpmath import iv, mpf

SWEEP = "data/sweep/n*.csv"
OUTDIR = "data/zeven"
PREC_CONST = 768
PREC = 320
X0 = 100
KMAX = 3
EPS_BITS = 90
FIELDS = ["label", "conductor", "mode", "R", "M", "J", "Mw", "lam_lo", "lam_hi", "lam_pos",
          "dminus_lo", "dminus_hi", "dplus_lo", "dplus_hi", "s0_lo", "s0_hi", "cert",
          "w_pari", "lr_iv", "lr_pari", "rel_diff", "seconds"]


def lo_f(x):
    return math.nextafter(float(x.a), -math.inf)


def hi_f(x):
    return math.nextafter(float(x.b), math.inf)


def pos(x):
    return x.a > 0


def neg(x):
    return x.b < 0


def nonzero(x):
    return pos(x) or neg(x)


def binom(n, k):
    return math.comb(n, k)


def bseries(x, k, eps_bits):
    """Interval for B_k(x) = (-1)^k k! sum_j (-x)^j / (j! (j+1)^{k+1}), x an interval > 0."""
    xf = float(x.b)
    J = int(3 * xf) + 10
    while True:
        rem = iv.mpf(math.factorial(k)) * x ** (J + 1) / iv.mpf(math.factorial(J + 1)) / (1 - x / (J + 2))
        if J + 2 > xf and float(rem.b) < 2.0 ** (-eps_bits):
            break
        J += 10
    s = iv.mpf(0)
    term = iv.mpf(1)
    for j in range(J + 1):
        if j:
            term = term * (-x) / j
        s = s + term / iv.mpf(j + 1) ** (k + 1)
    s = s * ((-1) ** k * math.factorial(k))
    return s + iv.mpf([-rem.b, rem.b])


def g_constants():
    """Enclosures of g_i = int_0^oo exp(-t) (log t)^i dt, i = 0..KMAX, at precision PREC_CONST."""
    old = iv.prec
    iv.prec = PREC_CONST
    x0 = iv.mpf(X0)
    L = -iv.log(x0)
    g = []
    for i in range(KMAX + 1):
        Gup = iv.mpf(math.factorial(i)) * iv.exp(-x0) / x0 ** (i + 1)
        Gi = iv.mpf([0, Gup.b])
        val = x0 * (Gi + bseries(x0, i, 400))
        for m in range(i):
            val = val - binom(i, m) * g[m] * L ** (i - m)
        g.append(val)
    iv.prec = old
    return g


def choose_M(N, k):
    c = 2 * math.pi / math.sqrt(N)
    M = 10
    while True:
        t = 2 * math.factorial(k) * c ** (-(k + 1)) * (M + 1) ** (-k) * math.exp(-c * (M + 1)) / (1 - math.exp(-c))
        if t < 2.0 ** (-EPS_BITS - 4):
            return M
        M += 10


def choose_Mw(N, t):
    c = 2 * math.pi / math.sqrt(N)
    M = 10
    while True:
        b = (2 / c) * math.exp(-c * t * (M + 1)) / (1 - math.exp(-c * t))
        if b < 2.0 ** (-EPS_BITS - 4):
            return M
        M += 10


class Cert:
    def __init__(self):
        self.g = g_constants()
        iv.prec = PREC
        self.pi = iv.pi
        self.logs = [None]

    def logn(self, n):
        while len(self.logs) <= n:
            self.logs.append(iv.log(iv.mpf(len(self.logs))))
        return self.logs[n]

    def lam_sum(self, N, k, an):
        """Interval for sum_{n>=1} a_n G_k(c n)."""
        M = choose_M(N, k)
        assert len(an) >= M
        c = 2 * self.pi / iv.sqrt(iv.mpf(N))
        kf = math.factorial(k)
        T1 = 2 * kf * c ** (-(k + 1)) * iv.mpf(M + 1) ** (-k) * iv.exp(-c * (M + 1)) / (1 - iv.exp(-c))
        A = sum(abs(an[n - 1]) for n in range(1, M + 1))
        X = c * M
        Xf = float(X.b)
        J = int(2.5 * Xf) + 10
        while True:
            RJ = kf * A * X ** (J + 1) / iv.mpf(math.factorial(J + 1)) / (1 - X / (J + 2))
            if J + 2 > Xf and float(RJ.b) < 2.0 ** (-EPS_BITS - 4):
                break
            J += 5
        # part 1: sum_i binom(k,i) g_i sum_n a_n (-log(c n))^{k-i} / (c n)
        logc = iv.log(c)
        U = [iv.mpf(0)] * (k + 1)           # U[e] = sum_n a_n (-log(c n))^e / n
        for n in range(1, M + 1):
            a = an[n - 1]
            if a == 0:
                continue
            v = -(logc + self.logn(n))
            t = iv.mpf(a) / n
            for e in range(k + 1):
                U[e] = U[e] + t
                t = t * v
        part1 = iv.mpf(0)
        for i in range(k + 1):
            part1 = part1 + binom(k, i) * self.g[i] * U[k - i]
        part1 = part1 / c
        # part 2: sum_n a_n B_k(c n) = (-1)^k k! sum_j (-c)^j/(j!(j+1)^{k+1}) S_j
        pw = [1] * (M + 1)
        coef = iv.mpf(1)
        part2 = iv.mpf(0)
        for j in range(J + 1):
            if j:
                coef = coef * (-c) / j
                for n in range(1, M + 1):
                    pw[n] *= n
            S = 0
            for n in range(1, M + 1):
                a = an[n - 1]
                if a:
                    S += a * pw[n]
            if S:
                part2 = part2 + coef * iv.mpf(S) / iv.mpf(j + 1) ** (k + 1)
        part2 = part2 * ((-1) ** k * kf)
        err = T1 + RJ
        val = part1 - part2 + iv.mpf([-err.b, err.b])
        return val, M, J

    def s0(self, N, t, an, Mw):
        """Interval for S0(t) = sum_n a_n exp(-c n t)/(c n), t a rational given as (p, q)."""
        c = 2 * self.pi / iv.sqrt(iv.mpf(N))
        ct = c * t[0] / t[1]
        q = iv.exp(-ct)
        z = iv.mpf(1)
        s = iv.mpf(0)
        for n in range(1, Mw + 1):
            z = z * q
            a = an[n - 1]
            if a:
                s = s + z * a / n
        tail = (2 / c) * iv.exp(-ct * (Mw + 1)) / (1 - q)
        return s / c + iv.mpf([-tail.b, tail.b])


def load_rows(nmax):
    rows = []
    for f in sorted(glob.glob(SWEEP)):
        with open(f) as fh:
            for r in csv.DictReader(fh):
                N = int(r["conductor"])
                if N > nmax or int(r["r_hi"]) < 2:
                    continue
                rows.append(r)
    return rows


def run_row(pari, cert, r):
    t0 = time.time()
    label = r["label"]
    N = int(r["conductor"])
    rlo, rhi = int(r["r_lo"]), int(r["r_hi"])
    ainvs = [int(x) for x in r["ainvs"].strip("[]").split(",")]
    E = pari.ellinit(ainvs)
    gr = pari.ellglobalred(E)
    assert int(gr[0]) == N, (label, "conductor mismatch")
    out = {"label": label, "conductor": N}
    w_pari = int(pari.ellrootno(E))
    out["w_pari"] = w_pari
    if rlo == rhi:
        mode, R = "pos", rhi
    else:
        mode, R = "nonvan", 0
    out["mode"], out["R"] = mode, R
    M = choose_M(N, R)
    Mw = choose_Mw(N, 5 / 6)
    an = [int(x) for x in pari.ellan(E, max(M, Mw))]
    out["Mw"] = Mw
    s1 = cert.s0(N, (1, 1), an, Mw)
    s65 = cert.s0(N, (6, 5), an, Mw)
    s56 = cert.s0(N, (5, 6), an, Mw)
    dminus = s65 - s56
    dplus = 2 * s1 - s65 - s56
    out.update({"dminus_lo": lo_f(dminus), "dminus_hi": hi_f(dminus),
                "dplus_lo": lo_f(dplus), "dplus_hi": hi_f(dplus),
                "s0_lo": lo_f(s1), "s0_hi": hi_f(s1)})
    if mode == "pos":
        val, M, J = cert.lam_sum(N, R, an)
        lam = 2 * val
        out.update({"M": M, "J": J, "lam_lo": lo_f(lam), "lam_hi": hi_f(lam), "lam_pos": int(pos(lam))})
        ok = pos(lam)
        if R % 2 == 1:
            ok = ok and nonzero(dplus)        # excludes w = +1, hence the case r_an = 2
        elif R >= 4:
            ok = False                         # not needed in this range
        lr = lam * 2 * cert.pi / iv.sqrt(iv.mpf(N))     # L^(R)(E,1) under r_an = R
    else:
        lam = 2 * s1
        out.update({"M": Mw, "J": 0, "lam_lo": lo_f(lam), "lam_hi": hi_f(lam), "lam_pos": int(pos(lam))})
        ok = nonzero(dminus) and nonzero(lam)
        lr = lam * 2 * cert.pi / iv.sqrt(iv.mpf(N))
    out["cert"] = int(bool(ok))
    lr_mid = (float(lr.a) + float(lr.b)) / 2
    out["lr_iv"] = f"{lr_mid:.15e}"
    try:
        ar = pari.ellanalyticrank(E)
        lp = float(ar[1])
        out["lr_pari"] = f"{lp:.15e}"
        out["rel_diff"] = f"{abs(lp - lr_mid) / max(abs(lr_mid), 1e-300):.3e}" if int(ar[0]) == R else "rank_differs"
    except Exception as ex:  # cross-check only
        out["lr_pari"] = "err"
        out["rel_diff"] = "err"
    out["seconds"] = f"{time.time() - t0:.2f}"
    return out


def make_pari():
    pari = cypari2.Pari()
    pari.allocatemem(256 * 10 ** 6, silent=True)
    pari.default("nbthreads", 1)
    pari.set_real_precision(38)
    return pari


def constants_mode():
    pari = make_pari()
    t0 = time.time()
    g = g_constants()
    iv.prec = PREC_CONST
    pari.set_real_precision(220)
    from mpmath import mp
    mp.prec = PREC_CONST
    euler = mpf(str(pari("Euler")).replace(" E", "e"))
    z3 = mpf(str(pari("zeta(3)")).replace(" E", "e"))
    pi = iv.pi
    lines = []
    for i, x in enumerate(g):
        lines.append(f"g_{i} in [{mpf(x.a)}, {mpf(x.b)}]  width {float(x.b - x.a):.3e}")
    gam = euler
    ref = [mp.mpf(1), -gam, gam ** 2 + mp.pi ** 2 / 6, -(gam ** 3 + gam * mp.pi ** 2 / 2 + 2 * z3)]
    for i in range(4):
        ga, gb = mp.mpf(g[i].a), mp.mpf(g[i].b)
        d = abs((ga + gb) / 2 - ref[i])
        lines.append(f"cross-check g_{i} vs PARI closed form (1, -Euler, Euler^2+zeta(2), "
                     f"-(Euler^3+3 Euler zeta(2)+2 zeta(3))): |mid - ref| = {float(d):.3e}, "
                     f"ref inside = {bool(ga <= ref[i] <= gb)}")
    lines.append(f"seconds {time.time() - t0:.1f}")
    os.makedirs(OUTDIR, exist_ok=True)
    path = os.path.join(OUTDIR, "gconst.txt")
    with open(path + ".part", "w") as fh:
        fh.write("\n".join(lines) + "\n")
    os.replace(path + ".part", path)
    print("\n".join(lines), flush=True)


def summary_mode():
    """Reads the finished shard files, writes data/zeven/summary.json and failures.csv."""
    import json
    files = sorted(glob.glob(os.path.join(OUTDIR, "cert_*of*.csv")))
    rows = []
    for f in files:
        with open(f) as fh:
            rows += list(csv.DictReader(fh))
    expect = load_rows(9999)
    labels = [r["label"] for r in rows]
    fails = [r for r in rows if r["cert"] != "1"]
    pos_rows = [r for r in rows if r["mode"] == "pos"]
    nv_rows = [r for r in rows if r["mode"] == "nonvan"]
    rd = [float(r["rel_diff"]) for r in rows if r["rel_diff"] not in ("err", "rank_differs")]
    wbad = [r["label"] for r in rows if
            (r["mode"] == "pos" and int(r["w_pari"]) != (-1) ** int(r["R"])) or
            (r["mode"] == "nonvan" and int(r["w_pari"]) != 1)]
    summ = {
        "files": files,
        "rows": len(rows),
        "expected_rows": len(expect),
        "same_label_set": sorted(labels) == sorted(r["label"] for r in expect),
        "duplicates": len(labels) - len(set(labels)),
        "pos_rows": len(pos_rows),
        "pos_by_R": {str(R): sum(1 for r in pos_rows if int(r["R"]) == R) for R in (2, 3)},
        "nonvan_rows": len(nv_rows),
        "certified": len(rows) - len(fails),
        "failures": len(fails),
        "min_lam_lo_pos": min(float(r["lam_lo"]) for r in pos_rows) if pos_rows else None,
        "min_abs_lam_nonvan": min(min(abs(float(r["lam_lo"])), abs(float(r["lam_hi"]))) for r in nv_rows) if nv_rows else None,
        "max_rel_diff_vs_pari": max(rd) if rd else None,
        "rel_diff_unavailable": sum(1 for r in rows if r["rel_diff"] in ("err", "rank_differs")),
        "w_pari_disagrees": wbad,
        "max_M": max(int(r["M"]) for r in rows) if rows else None,
        "max_seconds": max(float(r["seconds"]) for r in rows) if rows else None,
    }
    path = os.path.join(OUTDIR, "summary.json")
    with open(path + ".part", "w") as fh:
        json.dump(summ, fh, indent=1)
    os.replace(path + ".part", path)
    fpath = os.path.join(OUTDIR, "failures.csv")
    with open(fpath + ".part", "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=FIELDS)
        wr.writeheader()
        for r in fails:
            wr.writerow(r)
    os.replace(fpath + ".part", fpath)
    print(json.dumps(summ, indent=1), flush=True)


def main():
    if len(sys.argv) >= 2 and sys.argv[1] == "--summary":
        summary_mode()
        return
    if len(sys.argv) >= 2 and sys.argv[1] == "--constants":
        constants_mode()
        return
    if len(sys.argv) >= 3 and sys.argv[1] == "--labels":
        want = set(sys.argv[2].split(","))
        pari = make_pari()
        cert = Cert()
        for r in load_rows(9999):
            if r["label"] in want:
                print(run_row(pari, cert, r), flush=True)
        return
    W, K = int(sys.argv[1]), int(sys.argv[2])
    nmax = int(sys.argv[3]) if len(sys.argv) > 3 else 9999
    os.makedirs(OUTDIR, exist_ok=True)
    final = os.path.join(OUTDIR, f"cert_{W}of{K}.csv")
    part = final + ".part"
    if os.path.exists(final):
        print(f"{final} exists, nothing to do", flush=True)
        return
    done = set()
    if os.path.exists(part):
        with open(part) as fh:
            done = {r["label"] for r in csv.DictReader(fh)}
    rows = [r for r in load_rows(nmax) if int(r["conductor"]) % K == W]
    pari = make_pari()
    cert = Cert()
    print(f"start shard {W}/{K}: {len(rows)} curves, {len(done)} already done", flush=True)
    new = not os.path.exists(part)
    with open(part, "a", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=FIELDS)
        if new:
            wr.writeheader()
        for i, r in enumerate(rows):
            if r["label"] in done:
                continue
            out = run_row(pari, cert, r)
            wr.writerow(out)
            fh.flush()
            print(f"{i + 1}/{len(rows)} {out['label']} mode={out['mode']} R={out['R']} cert={out['cert']} "
                  f"lam=[{out['lam_lo']:.6g},{out['lam_hi']:.6g}] {out['seconds']}s", flush=True)
    os.replace(part, final)
    print(f"done shard {W}/{K} -> {final}", flush=True)


if __name__ == "__main__":
    main()
