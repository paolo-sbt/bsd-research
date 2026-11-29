#!/usr/bin/env python3
"""sel10k_cert.py -- interval certification of the numerical readings of the
2-part computation for 5000 <= N < 10000 (draft BSD.R01.FORM.P2.SEL10K, Part C).

For every row it encloses, in outward-rounded interval arithmetic (mpmath.iv),
the real numbers that the proof reads as integers, and checks that each
enclosure lies inside (n - 1/2, n + 1/2) for the claimed integer n:

  mode r0 : X0 = M0 g L(E,1)/Omega_1                      (claimed n0 != 0)
  mode v0 : V  = M0 g L(E,1)/Omega_1                      (claimed 0)
  mode r1 : J  = sqrt|D| L(E^D,1) M0 g/Omega_2            (claimed j != 0)
            Y  = B L'(E,1)/(n_inf Omega_1 hhat(P))       (claimed n0 != 0)
            plus the proof that P generates E(Q) modulo torsion (index 1).

In every mode the sign epsilon of the functional equation is certified from
the parameter identity (draft, Lemma C1). Exact data come from PARI (cypari2,
one process, nbthreads 1).

Usage (from bsd-research):
  python3 scripts/sel10k_cert.py OUT.csv K W [label ...]
processes the rows whose conductor N satisfies N mod K == W (all rows when
labels are given, restricted to those labels). OUT is written as OUT.part and
renamed when complete.
"""
import sys, os, csv, time, math
from fractions import Fraction
from mpmath import mp, iv, mpf, polyroots
import cypari2

DPS = 60
iv.dps = DPS
mp.dps = DPS + 30
pari = cypari2.Pari()
pari.allocatemem(int(os.environ.get("STACK_MB", "1000")) * 10**6, silent=True)
pari.default("nbthreads", 1)
pari('read("scripts/sel10k_2part.gp")')
pari('read("scripts/sel10k_cert.gp")')
GPF = {nm: pari(nm) for nm in ["c_ise0", "c_e0mult", "c_tamlcm", "c_nodiv", "c_twist", "s2_gcd_card"]}

HALF = iv.mpf(1) / 2

def lo(x): return x.a
def hi(x): return x.b
def ivabs_lo(x):
    if x.a > 0: return x.a
    if x.b < 0: return -x.b
    return mpf(0)
def ivabs_hi(x): return max(abs(x.a), abs(x.b))
def ivmax_abs(x, y):
    return iv.mpf([max(ivabs_lo(x), ivabs_lo(y)), max(ivabs_hi(x), ivabs_hi(y))])
def near_int(x):
    """the integer n with x inside (n - 1/2, n + 1/2), or None"""
    a, b = mpf(x.a), mpf(x.b)
    n = int(mp.nint((a + b) / 2))
    if a > n - mpf(1) / 2 and b < n + mpf(1) / 2:
        return n
    return None
def fmt(x): return mp.nstr(mpf(x), 15)

# ---------------------------------------------------------------- periods
def roots_cert(coef):
    """certified enclosures of the real roots of the integer cubic coef (high->low)"""
    a = [mpf(c) for c in coef]
    rts = polyroots(a, maxsteps=800, extraprec=400)
    f = lambda x: ((coef[0] * x + coef[1]) * x + coef[2]) * x + coef[3]
    fp = lambda x: (3 * coef[0] * x + 2 * coef[1]) * x + coef[2]
    out = []
    for r in rts:
        if abs(r.imag) > mpf(10) ** (-(DPS // 2)) * max(1, abs(r)):
            continue
        r = r.real
        d = mpf(10) ** (-25) * max(1, abs(r))
        X = iv.mpf([r - d, r + d])
        m = iv.mpf(r)
        fX = fp(X)
        assert fX.a * fX.b > 0, "f' contains 0"
        Nn = m - f(m) / fX
        assert Nn.a > X.a and Nn.b < X.b, "Newton not contracting"
        X = Nn
        for _ in range(10):
            mm = iv.mpf((X.a + X.b) / 2)
            Nn = mm - f(mm) / fp(X)
            X = iv.mpf([max(X.a, Nn.a), min(X.b, Nn.b)])
        out.append(X)
    return out

def agm(a, b):
    for _ in range(80):
        a, b = (a + b) / 2, iv.sqrt(a * b)
        if max(a.b, b.b) - min(a.a, b.a) < mpf(10) ** (-(DPS - 8)) * a.b:
            break
    return iv.mpf([min(a.a, b.a), max(a.b, b.b)])

def omega1_b(b2, b4, b6, sg):
    """w_1 of (AGM) for the equation Y^2 = x^3 + b2/4 x^2 + b4/2 x + b6/4; sg = sign of disc"""
    rts = roots_cert([4, b2, 2 * b4, b6])
    rts.sort(key=lambda x: x.a)
    assert (len(rts) == 3) == (sg > 0)
    if len(rts) == 3:
        e1, e2, e3 = rts          # increasing
        assert e1.b < e2.a and e2.b < e3.a
        return iv.pi / agm(iv.sqrt(e3 - e1), iv.sqrt(e3 - e2))
    e3 = rts[0]
    a = 3 * e3 + iv.mpf(b2) / 4
    bb = iv.sqrt(3 * e3 * e3 + iv.mpf(b2) * e3 / 2 + iv.mpf(b4) / 2)
    return 2 * iv.pi / agm(2 * iv.sqrt(bb), iv.sqrt(2 * bb + a))

def periods(bs, sg):
    """[Omega_1, Omega_2]: generators of Lambda cap R and of Lambda cap iR (Lemma C3)"""
    b2, b4, b6, b8 = bs
    return omega1_b(b2, b4, b6, sg), omega1_b(-b2, b4, -b6, sg)

# ---------------------------------------------------------------- L-series
def nterms(alpha_lo, need):
    """M with alpha*M >= need and 1/(2 alpha) < M"""
    return int(max(need / float(alpha_lo), 1 / (2 * float(alpha_lo)))) + 2

def tail_exp(alpha, M):
    """bound for |sum_{n>M} (a_n/n) e^{-alpha n}| with |a_n/n| <= 2 sqrt n (draft, Lemma C1)"""
    assert 1 / (2 * alpha.a) < M
    X = M + 1
    e = iv.exp(-alpha * X); sx = iv.sqrt(iv.mpf(X))
    return (2 * (sx * e + e * (sx / alpha + 1 / (sx * 2 * alpha ** 2)))).b

def S_ser(an, N, t, need=48.0):
    """interval for S(t) = sum (a_n/n) exp(-2 pi n t/sqrt N)"""
    al = 2 * iv.pi * t / iv.sqrt(iv.mpf(N))
    M = nterms(al.a, need)
    assert len(an) >= M, "not enough a_n"
    q = iv.exp(-al); z = iv.mpf(1); s = iv.mpf(0)
    for n in range(1, M + 1):
        z = z * q
        if an[n - 1]:
            s += iv.mpf(an[n - 1]) / n * z
    T = tail_exp(al, M)
    return s + iv.mpf([-T, T]), M

def E1(x):
    """interval for E_1(x), x > 0 an interval: DLMF 6.6.2 with alternating remainder"""
    s = iv.mpf(0); term = iv.mpf(1); k = 0
    xb = float(x.b)
    while True:
        k += 1
        term = term * x / k                    # x^k/k!
        tk = term / k
        s = s + tk if k % 2 == 1 else s - tk
        if k > 2 * xb + 4:
            nxt = term * x / (k + 1) / (k + 1)  # x^{k+1}/((k+1)(k+1)!)
            if nxt.b < mpf(10) ** (-(DPS - 5)):
                break
    r = nxt.b
    return -iv.euler - iv.log(x) + s + iv.mpf([-r, r])

def L1prime_ser(an, N, need=48.0):
    """interval for sum (a_n/n) E_1(2 pi n/sqrt N) (= L'(E,1)/2 when epsilon = +1)"""
    al = 2 * iv.pi / iv.sqrt(iv.mpf(N))
    M = nterms(al.a, need)
    assert len(an) >= M
    s = iv.mpf(0)
    for n in range(1, M + 1):
        if an[n - 1]:
            s += iv.mpf(an[n - 1]) / n * E1(al * n)
    e = iv.exp(-al)
    T = (2 / (al * iv.sqrt(iv.mpf(M + 1))) * iv.exp(-al * (M + 1)) / (1 - e)).b
    return s + iv.mpf([-T, T]), M

def epsilon_cert(an, N, need=48.0):
    """certified epsilon (W_N-eigenvalue) from V_eps(t) = S(t) - eps S(1/t) constant in t.
    Returns (eps, S(1)) or (None, ...)."""
    s1, _ = S_ser(an, N, iv.mpf(1), need)
    s65, _ = S_ser(an, N, iv.mpf(6) / 5, need)
    s56, _ = S_ser(an, N, iv.mpf(5) / 6, need)
    dplus = s65 - s56                       # = 0 if eps = +1
    dminus = (s65 + s56) - (s1 + s1)        # = 0 if eps = -1
    plus_ex = not (dplus.a <= 0 <= dplus.b)
    minus_ex = not (dminus.a <= 0 <= dminus.b)
    if plus_ex and not minus_ex:
        return -1, s1
    if minus_ex and not plus_ex:
        return 1, s1
    return None, s1

# ---------------------------------------------------------------- heights
def bvals(E):
    return [int(E[5]), int(E[6]), int(E[7]), int(E[8])]   # b2, b4, b6, b8 of ellinit

def phipsi_exact(bs, a, b):
    b2, b4, b6, b8 = bs
    a2, b2_ = a * a, b * b
    Ph = a2 * a2 - b4 * a2 * b2_ - 2 * b6 * a * b2_ * b - b8 * b2_ * b2_
    Ps = 4 * a2 * a * b + b2 * a2 * b2_ + 2 * b4 * a * b2_ * b + b6 * b2_ * b2_
    return Ph, Ps

def phipsi_iv(bs, A, B):
    b2, b4, b6, b8 = [iv.mpf(v) for v in bs]
    A2, B2 = A * A, B * B
    Ph = A2 * A2 - b4 * A2 * B2 - 2 * b6 * A * B2 * B - b8 * B2 * B2
    Ps = 4 * A2 * A * B + b2 * A2 * B2 + 2 * b4 * A * B2 * B + b6 * B2 * B2
    return Ph, Ps

def polyval_taylor_lb(c, m, r):
    """lower bound of |p| on [m-r, m+r], p = sum c[k] x^k (Fractions), via Taylor at m"""
    d = len(c) - 1
    # coefficients of p(m + h)
    tc = []
    for k in range(d + 1):
        s = Fraction(0)
        for j in range(k, d + 1):
            s += c[j] * math.comb(j, k) * m ** (j - k)
        tc.append(s)
    lb = abs(tc[0]) - sum(abs(tc[k]) * r ** k for k in range(1, d + 1))
    return lb

def rho_bounds(bs):
    """[rho_min, rho_max]: rigorous bounds for rho(x) = max(|Phi_1(x)|,|Psi_1(x)|)/max(1,|x|)^4
    on all of R (draft, Lemma C5). rho_min as an exact Fraction."""
    b2, b4, b6, b8 = bs
    Ph = [Fraction(-b8), Fraction(-2 * b6), Fraction(-b4), Fraction(0), Fraction(1)]   # low->high
    Ps = [Fraction(b6), Fraction(2 * b4), Fraction(b2), Fraction(4)]
    Phr = [Fraction(1), Fraction(0), Fraction(-b4), Fraction(-2 * b6), Fraction(-b8)]  # t^4 Phi_1(1/t)
    Psr = [Fraction(0), Fraction(4), Fraction(b2), Fraction(2 * b4), Fraction(b6)]     # t^4 Psi_1(1/t)
    rmax = max(sum(abs(v) for v in Ph), sum(abs(v) for v in Ps))
    def est(F, G):
        best = None
        for i in range(4001):
            x = -1 + i / 2000.0
            v = max(abs(sum(float(F[k]) * x ** k for k in range(len(F)))),
                    abs(sum(float(G[k]) * x ** k for k in range(len(G)))))
            best = v if best is None else min(best, v)
        return best
    def certify(F, G, goal):
        stack = [(Fraction(-1), Fraction(1), 0)]
        while stack:
            u, v, dep = stack.pop()
            m, r = (u + v) / 2, (v - u) / 2
            lb = max(polyval_taylor_lb(F, m, r), polyval_taylor_lb(G, m, r))
            if lb >= goal:
                continue
            if dep > 60:
                return False
            stack.append((u, m, dep + 1)); stack.append((m, v, dep + 1))
        return True
    out = []
    for F, G in ((Ph, Ps), (Phr, Psr)):
        e = est(F, G)
        goal = Fraction(e).limit_denominator(10**12) / 4
        while not certify(F, G, goal):
            goal /= 16
        out.append(goal)
    return min(out), rmax

def hhat_e0(bs, a, b, rho_min, rho_max, nsteps):
    """interval for hhat(Q) (ledger normalisation) for Q in E_0(Q) non-torsion with x(Q)=a/b
    in lowest terms (draft, Lemma C4): hhat(Q) = h(Q) + sum_{n>=0} 4^{-(n+1)} log rho(x(2^n Q))."""
    old = iv.dps
    iv.dps = 6 * DPS
    try:
        return _hhat_e0(bs, a, b, rho_min, rho_max, nsteps)
    finally:
        iv.dps = old

def _hhat_e0(bs, a, b, rho_min, rho_max, nsteps):
    a, b = int(a), int(b)
    k = 0
    # exact doublings while the numbers stay small
    while k < nsteps and max(abs(a), abs(b)).bit_length() < 3000:
        Ph, Ps = phipsi_exact(bs, a, b)
        assert math.gcd(Ph, Ps) == 1, "Lemma C4 gcd"
        a, b = Ph, Ps
        k += 1
    s0 = max(abs(a), abs(b))
    tot = iv.log(iv.mpf(s0)) / iv.mpf(4) ** k            # 4^{-k} h(2^k Q)
    A = iv.mpf(a) / s0; B = iv.mpf(b) / s0
    w = iv.mpf(1) / iv.mpf(4) ** k
    n = k
    while n < nsteps:
        Ph, Ps = phipsi_iv(bs, A, B)
        mF = ivmax_abs(Ph, Ps)
        if not (mF.a > 0) or mpf(mF.b) - mpf(mF.a) > mpf(10) ** (-40) * mpf(mF.a):
            break                        # stop here; the tail bound below covers n, n+1, ...
        mA = ivmax_abs(A, B)
        w = w / 4
        tot += w * (iv.log(mF) - 4 * iv.log(mA))
        A, B = Ph / mF, Ps / mF
        n += 1
    nsteps = n
    L = max(abs(math.log(float(rho_max))), abs(math.log(float(rho_min))), 1.0) * 1.0001
    T = (iv.mpf(L) / 3 / iv.mpf(4) ** nsteps).b
    return tot + iv.mpf([-T, T])

def xab(R):
    x = pari(R)[0]
    return int(pari.numerator(x)), int(pari.denominator(x))

# ---------------------------------------------------------------- per-row routines
def common(avec):
    E = pari.ellinit(pari(str(avec)))
    gr = pari.ellglobalred(E)
    assert str(gr[1]) == "[1, 0, 0, 0]", "model not minimal"
    N = int(gr[0])
    sg = int(pari.sign(E[11]))      # sign of the discriminant
    return E, N, sg

def run_r0(row, mode):
    avec = row["ainvs"]; E, N, sg = common(avec)
    M0, g = int(row["M0"]), int(row["g"])
    an = [int(v) for v in pari.ellan(E, nterms(2 * math.pi * (5 / 6) / math.sqrt(N) * 0.999, 48.0) + 5)]
    eps, s1 = epsilon_cert(an, N)
    O1, O2 = periods(bvals(E), sg)
    X = M0 * g * (2 * s1) / O1
    n = near_int(X)
    res = {"eps": eps, "X_lo": fmt(X.a), "X_hi": fmt(X.b), "Omega1": fmt(O1.a)}
    if mode == "r0":
        ok = eps == -1 and n is not None and n != 0 and n == int(row["n0"])
    else:
        ok = eps == -1 and n == 0
    res["n"] = n
    return ok, res

QLIST = [53, 101, 211, 401, 809, 1601]
HCAP = 20000

def run_r1(row):
    avec = row["ainvs"]; E, N, sg = common(avec)
    M0, g, ninf = int(row["M0"]), int(row["g"]), int(row["ninf"])
    D, j, n0 = int(row["twist_D"]), int(row["twist_int"]), int(row["n0"])
    res = {}
    P = pari(row["point"])
    assert int(pari.ellisoncurve(E, P)) == 1 and int(pari.ellorder(E, P)) == 0, "point"
    bs = bvals(E)
    # (1) epsilon and L'(E,1)
    an = [int(v) for v in pari.ellan(E, nterms(2 * math.pi * (5 / 6) / math.sqrt(N) * 0.999, 48.0) + 5)]
    eps, _ = epsilon_cert(an, N)
    res["eps"] = eps
    if eps != 1:
        return False, res
    l1, _ = L1prime_ser(an, N)
    Lp = 2 * l1
    # (2) periods
    O1, O2 = periods(bs, sg)
    assert ninf == (2 if sg > 0 else 1)
    # (3) twist: epsilon and L(E^D,1)
    Mt = None
    tw = GPF["c_twist"](pari(str(avec)), D, 1)
    ND = int(tw[1])
    Mt = nterms(2 * math.pi * (5 / 6) / math.sqrt(ND) * 0.999, 40.0) + 5
    tw = GPF["c_twist"](pari(str(avec)), D, Mt)
    ant = [int(v) for v in tw[2]]
    epsD, s1D = epsilon_cert(ant, ND, 40.0)
    res["epsD"] = epsD; res["ND"] = ND
    J = iv.sqrt(iv.mpf(-D)) * (2 * s1D) * M0 * g / O2
    jn = near_int(J)
    res["J_lo"] = fmt(J.a); res["J_hi"] = fmt(J.b); res["j"] = jn
    if epsD != -1 or jn is None or jn == 0 or jn != j:
        return False, res
    B = 16 * M0 * abs(jn)
    # (4) height of P
    rmin, rmax = rho_bounds(bs)
    res["log10_rho_min"] = round(math.log10(float(rmin)), 2)
    cP, Q = GPF["c_e0mult"](E, P, N, 1000)
    cP = int(cP)
    qa, qb = xab(Q)
    hQ = hhat_e0(bs, qa, qb, rmin, rmax, 60)
    hP = hQ / (cP * cP)
    # cross-check only (not used): PARI floating values of hhat(P) and of Omega_1, Omega_2
    pr = pari('(av,P)->my(E=ellinit(av));concat([ellheight(E,P)],s2_periods(E))')(pari(str(avec)), P)
    res["xchk_log10"] = round(max(math.log10(abs(float(mpf(hP.a)) - float(pr[0])) + 1e-300),
                                  math.log10(abs(float(mpf(O1.a)) - float(pr[1])) + 1e-300),
                                  math.log10(abs(float(mpf(O2.a)) - float(pr[2])) + 1e-300)), 1)
    res["cP"] = cP; res["hP_lo"] = fmt(hP.a); res["hP_width"] = mp.nstr(mpf(hP.b) - mpf(hP.a), 3)
    # (5) index 1: P generates E(Q)/tors
    c = int(GPF["c_tamlcm"](E))
    beta = -iv.log(iv.mpf(rmin.numerator) / rmin.denominator) / 3
    q0 = None
    for qq in QLIST:
        tau = iv.mpf(c * c) * hP / (qq * qq)
        Xb = iv.exp(tau.b + beta)
        H = int(mp.floor(Xb.b)) + 1
        if H <= HCAP:
            q0 = qq; break
    res["c"] = c
    if q0 is None:
        res["fail"] = "H too large"
        return False, res
    res["q0"] = q0; res["H"] = H
    if int(GPF["c_nodiv"](E, P, q0 - 1)) != 1:
        res["fail"] = "divisible"
        return False, res
    pts = pari.ellratpoints(E, H)
    npts = 0
    taub = tau.b
    for R in pts:
        if int(pari.ellorder(E, R)) != 0:
            continue
        if int(GPF["c_ise0"](E, R, N)) != 1:
            continue
        npts += 1
        ra, rb = xab(R)
        hR = hhat_e0(bs, ra, rb, rmin, rmax, 30)
        if not (hR.a > taub):
            res["fail"] = "small point %s" % str(R)
            return False, res
    res["npts"] = npts
    # (6) the BSD quotient times B
    Y = B * Lp / (ninf * O1 * hP)
    yn = near_int(Y)
    res["Y_lo"] = fmt(Y.a); res["Y_hi"] = fmt(Y.b); res["n0"] = yn
    ok = yn is not None and yn != 0 and yn == n0
    return ok, res

# ---------------------------------------------------------------- driver
V38 = [["8160c1",[0, -1, 0, -2830, 58900]],["8370d1",[1, -1, 0, -2175, 38861]],["8490d1",[1, 1, 0, -42, 144]],["8520f1",[0, -1, 0, -145, 757]],["8526d1",[1, 1, 0, 24, 624]],["8568d1",[0, 0, 0, -804, 8836]],["8694b1",[1, -1, 0, -36, 76]],["8904a1",[0, -1, 0, 23, 301]],["8946b1",[1, -1, 0, 9, -7]],["8946l1",[1, -1, 0, -441, 9261]],["8976f1",[0, -1, 0, -184, 1024]],["8988d1",[0, 1, 0, -82, 161]],["9048n1",[0, 1, 0, -7779, -259434]],["9072j1",[0, 0, 0, -171, 954]],["9156b1",[0, -1, 0, -29, 54]],["9198j1",[1, -1, 1, -767, 7975]],["9306a1",[1, -1, 0, 147, -2395]],["9372b1",[0, -1, 0, -2197, 39601]],["9504d1",[0, 0, 0, -12, 160]],["9520c1",[0, 0, 0, -1867, 35674]],["9520l1",[0, -1, 0, -680, 25072]],["9594e1",[1, -1, 0, -21, 41]],["9594j1",[1, -1, 0, -585, -563]],["9798a1",[1, 1, 0, -90896, 11463936]],["9798k1",[1, 0, 0, -610, 4676]],["9800h1",[0, -1, 0, -3033, 65437]],["9864c1",[0, 0, 0, 21, 86]],["9876b1",[0, 1, 0, -70, 209]],["9882e1",[1, -1, 0, -1032, 13022]],["9882i1",[1, -1, 1, -47, 55]],["9888d1",[0, 1, 0, -3457, 78191]],["9888j1",[0, 1, 0, -17, 159]],["9936bb1",[0, 0, 0, -219, 1226]],["9936bw1",[0, 0, 0, -1899, -31846]],["9936f1",[0, 0, 0, -243, 1026]],["9942d1",[1, 0, 1, -197, -484]],["9942e1",[1, 0, 1, -27, -26]],["9978a1",[1, 1, 0, -536, 4560]]]

def load_rows():
    rows = []
    for r in csv.DictReader(open("data/sel10k/sel10k_2part.csv")):
        if r["status"] != "certified":
            continue
        rows.append({"label": r["curve"], "cls": r["class"], "N": int(r["conductor"]),
                     "mode": "r0" if r["r_an"] == "0" else "r1", "ainvs": r["ainvs"],
                     "M0": r["M0"], "g": r["g"], "ninf": r["ninf"], "n0": r["n0"],
                     "twist_D": r["twist_D"], "twist_int": r["twist_int"], "point": r["point"]})
    d = {}
    for line in open("data/sel10k/sel10k_8190a.out"):
        if " = " in line:
            k, v = line.split(" = ", 1); d[k.strip()] = v.strip()
    rows.append({"label": "8190a1", "cls": "8190a", "N": 8190, "mode": "r1",
                 "ainvs": "[1, -1, 0, 30, 0]", "M0": d["M0"], "g": d["g"], "ninf": d["ninf"],
                 "n0": d["n0"], "twist_D": d["twist_D"], "twist_int": d["twist_int"],
                 "point": d["point"]})
    for lab, av in V38:
        E = pari.ellinit(pari(str(av)))
        N = int(pari.ellglobalred(E)[0])
        M0 = int(pari('lcm(Vec(ellisomat(ellinit(%s))[2][,1]))' % str(av)))
        g = int(GPF["s2_gcd_card"](E, N, 20))
        rows.append({"label": lab, "cls": lab[:-1], "N": N, "mode": "v0", "ainvs": str(av),
                     "M0": str(M0), "g": str(g), "ninf": "", "n0": "0", "twist_D": "",
                     "twist_int": "", "point": ""})
    return rows

def main():
    out, K, W = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    labels = set(sys.argv[4:])
    rows = load_rows()
    if labels:
        rows = [r for r in rows if r["label"] in labels or r["cls"] in labels]
    else:
        rows = [r for r in rows if r["N"] % K == W]
    fields = ["label", "class", "mode", "ok", "ms", "detail"]
    tmp = out + ".part"
    t00 = time.time(); nok = 0
    with open(tmp, "w", newline="") as fh:
        wr = csv.writer(fh); wr.writerow(fields)
        for i, r in enumerate(rows):
            t0 = time.time()
            try:
                if r["mode"] == "r1":
                    ok, res = run_r1(r)
                else:
                    ok, res = run_r0(r, r["mode"])
            except Exception as ex:      # recorded as a failed row
                ok, res = False, {"error": repr(ex)[:200]}
            nok += ok
            wr.writerow([r["label"], r["cls"], r["mode"], int(ok), int(1000 * (time.time() - t0)),
                         ";".join("%s=%s" % kv for kv in res.items())])
            fh.flush()
            if (i + 1) % 25 == 0 or i + 1 == len(rows):
                print("progress %d/%d ok=%d elapsed=%.0fs" % (i + 1, len(rows), nok, time.time() - t00),
                      flush=True)
    os.replace(tmp, out)
    print("done rows=%d ok=%d" % (len(rows), nok), flush=True)

if __name__ == "__main__":
    main()
