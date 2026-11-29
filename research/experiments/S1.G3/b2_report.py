# B2 report: discrimination table. usage: python3 b2_report.py  (reads b_kernel_*.txt, b2raw/, optional b2big/)
import sys, os, math, collections
import numpy as np
from mpmath import mp, mpf, pi, log, euler, sqrt, gamma
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b2_analyze import *
HERE = os.path.dirname(os.path.abspath(__file__))
MS = [1, 2, 3, 5, 7, 11, 13]
def rfun(D, k):  # number of ideals of norm k, h=1
    return sum(kron(D, d) for d in range(1, k + 1) if k % d == 0)
def kron(D, n):
    if n == 1: return 1
    # multiplicative Kronecker symbol (D/n), D odd
    r = 1; f = {}; x = n; p = 2
    while x > 1:
        while x % p == 0: f[p] = f.get(p, 0) + 1; x //= p
        p += 1
    for p, e in f.items():
        if p == 2: s = 1 if D % 8 in (1, 7) else -1
        else:
            a = D % p; s = 0 if a == 0 else (1 if pow(a, (p - 1) // 2, p) == 1 else -1)
        r *= s**e
    return r
def big_series(N, d, m):
    fn = os.path.join(HERE, 'b2big', f's_{N}_{d}_m{m}.txt')
    if not os.path.exists(fn) or os.path.getsize(fn) == 0: return None
    SG = collections.defaultdict(dict); PS = {}
    for line in open(fn):
        f = line.split()
        if f[0] == 'PS': PS[int(f[1])] = mpf(f[2])
        else: SG[int(f[1])][float(f[2])] = mpf(f[3])
    return SG, PS
def lam_at(SG_X, X, m, P0, P1, A, Bp, c, deg=4):
    ys = [Rval(s, X, SG_X[s], m, P0, P1, A, Bp, c) for s in SM1]
    return polyext(SM1, ys, deg)
def run(N, d, a, out, ms=None):
    ker = load_kernel(N, a)
    rows = []
    for m in (ms or MS):
        k = ker[m]; P0, P1, P2 = k['P0'], k['P1'], k['P2']; c = mpf(N) / (m * d); A = c * P0
        Bp = P1 / P0 - log(mpf(d) / (4 * pi * N)) + euler
        _, res = analyze(N, d, a, [m]); r = res[m]
        lam = r['lam_main']; err = r['err']; rho = float(k['rho'])
        # big-run estimates
        bg = big_series(N, d, m); big = None
        if bg:
            SG, PS = bg
            Xs = sorted(SG)
            lx = {X: lam_at(SG[X], X, m, P0, P1, A, Bp, c) for X in Xs}
            sel = [X for X in Xs if X >= 10**8]
            w1 = [lx[X] for X in Xs if 10**7 <= X <= 3 * 10**7 + 1 or (3 * 10**7 < X <= 10**8)]
            # windows (geometric): [1e7,3e7], [3e7,1e8], [1e8,3e8]
            def wm(lo, hi):
                v = [lx[X] for X in Xs if lo <= X <= hi]; return (np.mean(v), len(v)) if v else (None, 0)
            wins = [wm(10**7, 3 * 10**7), wm(3 * 10**7, 10**8), wm(10**8, 3 * 10**8)]
            vals = [w[0] for w in wins if w[0] is not None]
            big = dict(wins=wins, mean=np.mean(vals[-2:]) if len(vals) >= 2 else vals[-1], spread=(max(vals) - min(vals)) if len(vals) > 1 else None,
                       sharp_3e8=lx[max(Xs)], sharp_spread_last=(max(lx[X] for X in sel) - min(lx[X] for X in sel)) if sel else None)
            xs = sorted(x for x in PS if x >= 10**8)
            if len(xs) > 3:
                Y = np.array([float(PS[x]) / x for x in xs]); Lg = np.array([math.log(x) for x in xs])
                sl, ic = np.polyfit(Lg, Y, 1); big['Afit'] = sl; big['Bfit'] = ic / sl
        # variants
        L1 = pi / sqrt(d); rm = rfun(-d, m); s1 = sum(dd for dd in range(1, m + 1) if m % dd == 0)
        fin0 = float(k['k0'] - rm + 12 * mpf(s1) / (N - 1))
        v1 = float(sqrt(d) / pi * rm * pi**2 / 6 * L1)
        v2 = float(pi**2 / 6 * P0); v3 = float(P0); v4 = float(pi**2 / 6) * fin0
        a_ = -(log(4 * pi * m) + euler); g1 = -a_; g2 = a_**2 / 2 - pi**2 / 12
        v5 = float(2 * P1 * g1 + 2 * P0 * g2)
        rows.append(dict(m=m, rho=rho, lam=lam, err=err, M1big=big, M2=r['M2'], A=float(r['A']), Afit=r['Afit'], Bp=float(r['Bp']), Bfit=r['Bfit'],
                         var=dict(V1=v1, V2=v2, V3=v3, V4=abs(v4), V5=abs(v5)), err_deg=r['err_deg']))
    return rows
def fmt(x, n=5): return 'NA' if x is None else f'{x:.{n}g}'
if __name__ == '__main__':
    pairs = [(17, 7, '7'), (37, 43, '43')]
    EXT = len(sys.argv) > 1 and sys.argv[1] == 'ext'
    fname = 'b2_results_ext.txt' if EXT else 'b2_results.txt'
    with open(os.path.join(HERE, fname), 'w') as out:
        for (N, d, a) in pairs:
            rows = run(N, d, a, out, [m for m in range(1, 41) if m % N] if EXT else None)
            out.write(f"== pair (N,D)=({N},-{d}) ==\n")
            out.write("m  rho(m)  lam_M1(X<=1e7,mean)  err_strict(spread over X=1e6,3e6,1e7)  |rho-lam|/err  err_deg(3 vs 5)  M2(deg8,10,12,14)\n")
            for r in rows:
                out.write(f"{r['m']:3d} {r['rho']:.6f} {r['lam']:.6f} {r['err']:.2e} {abs(r['rho']-r['lam'])/r['err']:.2f} {r['err_deg']:.1e} {[round(float(v),3) for v in r['M2'].values()]}\n")
            out.write("fitted vs predicted density (X<=1e7): m, A_pred, A_fit, B'_pred, B'_fit\n")
            for r in rows: out.write(f"{r['m']:3d} {r['A']:.5f} {r['Afit']:.5f} {r['Bp']:.5f} {r['Bfit']:.5f}\n")
            out.write("variants: |rho_var - lam| ~ shift (both signs); count of m with shift >= 10 err_strict\n")
            for vn in ['V1', 'V2', 'V3', 'V4', 'V5']:
                cnt = sum(1 for r in rows if r['var'][vn] >= 10 * r['err'])
                out.write(f"{vn}: shifts {[round(r['var'][vn],4) for r in rows]}  count(>=10 err_strict)={cnt}\n")
            if any(r['M1big'] for r in rows):
                out.write("big run (X up to 3e8): window means of lam_X over [1e7,3e7],[3e7,1e8],[1e8,3e8]; spread; sharp lam at 3e8; fitted A,B' (X>=1e8)\n")
                for r in rows:
                    b = r['M1big']
                    if not b: continue
                    out.write(f"{r['m']:3d} rho={r['rho']:.6f} wins={[ (round(w[0],6), w[1]) for w in b['wins'] if w[0] is not None]} spread={fmt(b['spread'])} sharp3e8={b['sharp_3e8']:.6f} Afit={fmt(b.get('Afit'),6)} Bfit={fmt(b.get('Bfit'),5)}\n")
                for vn in ['V1', 'V2', 'V3', 'V4', 'V5']:
                    cnt = sum(1 for r in rows if r['M1big'] and r['M1big']['spread'] and r['var'][vn] >= 10 * r['M1big']['spread'])
                    out.write(f"{vn}: count(shift >= 10 * spread_big)={cnt}\n")
    print(open(os.path.join(HERE, fname)).read())
