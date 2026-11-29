# A0 part (d): Hilbert symbols, N=389, n<=10^4
import math, sys
import numpy as np
sys.path.insert(0, 'bsd-research/research/experiments/S1.G3')
from a0_lemmaT import eps, factor, NMAX
N = 389
def val(a, p):
    v = 0
    while a % p == 0: a //= p; v += 1
    return v, a
def leg(u, p): 
    r = pow(u % p, (p-1)//2, p)
    return 1 if r == 1 else -1
def hilb(a, b, p):
    al, u = val(a, p); be, v = val(b, p)
    if p == 2:
        e = lambda x: ((x-1)//2) % 2
        w = lambda x: ((x*x-1)//8) % 2
        t = e(u)*e(v) + al*w(v) + be*w(u)
        return -1 if t % 2 else 1
    s = (-1)**(al*be*((p-1)//2) % 2)
    s *= leg(u, p)**be if be else 1
    s *= leg(v, p)**al if al else 1
    return s
def primes_of(x):
    return list(factor(x).keys()) if x > 1 else []
def norm_rep(a, D):
    """is a represented by x^2+xy+((1-D)/4)y^2 (principal form)?"""
    Dm = -D
    ymax = int(math.isqrt(4*a // Dm)) + 1
    y = np.arange(-ymax, ymax + 1, dtype=np.int64)
    t = 4*a - Dm*y*y
    ok = t >= 0
    s = np.sqrt(np.where(ok, t, 0)).astype(np.int64)
    for dlt in (-1, 0, 1):
        ss = s + dlt
        if np.any(ok & (ss*ss == t) & (ss >= 0) & (((ss - y) % 2) == 0)): return True
    return False
def run(D, nmax=10**4, mmax=4):
    Dm = -D; pD = primes_of(Dm)
    stats = dict(n=0, mism_minus=0, mism_plus=0, parity_bad=0, Dprime_tests=0, Dprime_bad=0)
    examples = []
    for n in range(1, nmax+1):
        if math.gcd(n, Dm) != 1 or n % N == 0: continue
        fac = factor(n) if n > 1 else {}
        I = sorted(p for p in fac if eps(D, p) == -1 and fac[p] % 2 == 1)
        cand = sorted(set([2, N] + list(fac) + pD))
        for sgn in (-1, +1):
            b = sgn*n*N
            ram = [p for p in cand if hilb(D, b, p) == -1]
            ramnotD = sorted(p for p in ram if Dm % p)
            pred = sorted(set([N] + I))
            if ramnotD != pred:
                stats['mism_minus' if sgn == -1 else 'mism_plus'] += 1
                if len(examples) < 5: examples.append((D, n, sgn, ramnotD, pred))
            # infinity: ramified iff both negative: sgn=-1 yes, sgn=+1 no
            tot = len(ram) + (1 if sgn == -1 else 0)   # includes primes dividing D when ramified
            if tot % 2: stats['parity_bad'] += 1       # product formula sanity
            # primes dividing D: unramified when a = m|D| -/+ nN is a norm
            for m in range(1, mmax+1):
                a = m*Dm + (n*N if sgn == +1 else -n*N)
                if a <= 0 or math.gcd(a, Dm) != 1: continue
                if norm_rep(a, D):
                    stats['Dprime_tests'] += 1
                    if any(hilb(D, b, p) == -1 for p in pD): stats['Dprime_bad'] += 1
        stats['n'] += 1
    return stats, examples
if __name__ == '__main__':
    for D in (-43, -163, -15, -23):
        s, ex = run(D)
        print(D, s)
        for e in ex: print("   example", e)
        sys.stdout.flush()
