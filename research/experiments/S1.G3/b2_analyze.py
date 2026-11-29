# B2 analysis: lambda(m) = lim_{sigma->0+} R_m(sigma) by M1 (truncation + density tail, extrapolation in sigma) and M2 (sigma in [1,3]).
import sys, os, math, re
import numpy as np
from mpmath import mp, mpf, gamma, log, pi, euler, binomial, cos, sqrt
mp.dps = 30
HERE = os.path.dirname(os.path.abspath(__file__))
SM1 = [0.005,0.0075,0.01,0.015,0.02,0.025,0.03,0.04,0.05,0.06,0.08,0.1]
def num(s): return mpf(s.replace(' E','e').replace('E','e'))
def load_kernel(N, a):
    rows = {}
    for line in open(os.path.join(HERE, f'b_kernel_{N}_{a}.txt')):
        line = line.replace(' E', 'e')
        f = line.split()
        rows[int(f[0])] = dict(b0=num(f[1]), k0=num(f[2]), l2=num(f[3]), fin=num(f[4]), ks=num(f[5]),
                               P0=num(f[6]), P1=num(f[7]), P2=num(f[8]), rho=num(f[9]), b2=num(f[10]))
    return rows
def load_series(N, d, m):
    SG = {}; PS = {}
    for line in open(os.path.join(HERE, 'b2raw', f's_{N}_{d}_m{m}.txt')):
        f = line.split()
        if f[0] == 'PS': PS[int(f[1])] = mpf(f[2])
        else: SG[(int(f[1]), float(f[2]))] = mpf(f[3])
    return SG, PS
def aq(sig, q):
    return sum(binomial(-(sig + k + 1), q - 1 - k) / (sig + k + 1) for k in range(q))
def tail(sig, X, A, Bp, c, qmax=6):
    sig = mpf(sig); X = mpf(X); s = mpf(0)
    for q in range(1, qmax + 1):
        e = sig + q - 1
        s += aq(sig, q) * c**(-(sig + q)) * X**(1 - sig - q) * ((log(X) + Bp + 1) / e + 1 / e**2)
    return A * s
def Rval(sig, X, S, m, P0, P1, A, Bp, c):
    f = (4 * pi * m)**(-mpf(sig)) * gamma(1 + mpf(sig))
    return 2 * f * (S + tail(sig, X, A, Bp, c)) - 2 * P0 / mpf(sig)**2 - 2 * P1 / mpf(sig)
def polyext(xs, ys, deg):
    xs = np.array([float(x) for x in xs]); ys = np.array([float(y) for y in ys])
    co = np.polynomial.polynomial.polyfit(xs, ys, deg)
    return co[0]
def cheb_ext(xs, ys, deg):
    # Chebyshev-basis least squares on [1,3], evaluated at sigma=0 (x=-2)
    xs = np.array([float(x) for x in xs]); ys = np.array([float(y) for y in ys])
    t = xs - 2.0
    co = np.polynomial.chebyshev.chebfit(t, ys, deg)
    return np.polynomial.chebyshev.chebval(-2.0, co)
def analyze(N, d, a, ms, X_list=(10**6, 3 * 10**6, 10**7), verbose=True):
    ker = load_kernel(N, a); out = {}
    for m in ms:
        k = ker[m]; P0, P1 = k['P0'], k['P1']
        c = mpf(N) / (m * d)
        A = c * P0; lam1 = P1 / P0
        Bp = lam1 - log(mpf(d) / (4 * pi * N)) + euler
        SG, PS = load_series(N, d, m)
        # fitted A, B' from partial sums S1(X') = A X (log X + B') over X' in [1e6,1e7]
        xs = sorted(x for x in PS if x >= 10**6)
        Y = np.array([float(PS[x]) / x for x in xs]); L = np.array([math.log(x) for x in xs])
        slope, icpt = np.polyfit(L, Y, 1)
        Af = slope; Bf = icpt / slope
        res = {'A': A, 'Bp': Bp, 'Afit': Af, 'Bfit': Bf}
        lam = {}; lamf = {}
        for X in X_list:
            ys = [Rval(s, X, SG[(X, s)], m, P0, P1, A, Bp, c) for s in SM1]
            ysf = [Rval(s, X, SG[(X, s)], m, P0, P1, mpf(Af), mpf(Bf), c) for s in SM1]
            lam[X] = {deg: polyext(SM1, ys, deg) for deg in (3, 4, 5)}
            lamf[X] = {deg: polyext(SM1, ysf, deg) for deg in (3, 4, 5)}
            lam[X]['raw'] = [float(y) for y in ys]
        res['lam'] = lam; res['lamfit'] = lamf
        main = [lam[X][4] for X in X_list]
        res['lam_main'] = float(np.mean(main)); res['err'] = max(main) - min(main)
        res['err_deg'] = max(abs(lam[X][3] - lam[X][5]) for X in X_list)
        # M2
        s2 = sorted(s for (x, s) in SG if s >= 1 and x == 10**7)
        ys2 = [Rval(s, 10**7, SG[(10**7, s)], m, P0, P1, A, Bp, c) for s in s2]
        res['M2'] = {deg: cheb_ext(s2, ys2, deg) for deg in (8, 10, 12, 14)}
        res['rho'] = float(k['rho'])
        out[m] = res
    return ker, out
if __name__ == '__main__':
    N, d, a = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    ms = [int(x) for x in sys.argv[4].split(',')]
    ker, out = analyze(N, d, a, ms)
    for m, r in out.items():
        print(f"m={m} A={float(r['A']):.6f} Afit={r['Afit']:.6f}  B'={float(r['Bp']):.5f} B'fit={r['Bfit']:.5f}  rho={r['rho']:.6f} lam(M1,deg4,mean over X)={r['lam_main']:.6f} err(X-spread)={r['err']:.2e} err(deg3-5)={r['err_deg']:.2e}  M2(deg 8,10,12,14)={[round(float(v),4) for v in r['M2'].values()]}")
