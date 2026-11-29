# C0: exact check of T_1 = w_1 * T_0 and T_2 = w_2 * T_0 (Dirichlet convolution), as integer coefficient vectors
# on the monomials log p, log p log q (monomial keys are sorted tuples of primes; coefficient of the monomial).
import sys, math
sys.path.insert(0, '.')
from a0_lemmaT import eps, factor, T_def, NMAX
from functools import lru_cache

def pmul(a, b):
    r = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            k = tuple(sorted(k1 + k2)); r[k] = r.get(k, 0) + v1 * v2
    return r
def padd(a, b, c=1):
    r = dict(a)
    for k, v in b.items(): r[k] = r.get(k, 0) + c * v
    return {k: v for k, v in r.items() if v}

def run(D):
    @lru_cache(maxsize=None)
    def w1(e):  # (1-eps) Lambda, as polynomial in the log's
        f = factor(e) if e > 1 else {}
        if len(f) != 1: return {}
        (p, k), = f.items()
        c = 1 - eps(D, e)
        return {(p,): c} if c else {}
    @lru_cache(maxsize=None)
    def w2(e):
        f = factor(e) if e > 1 else {}
        if not (1 <= len(f) <= 2): return {}
        # divisors e1 of e with e1, e/e1 both prime powers
        res = {}
        ds = [1]
        for p, k in f.items(): ds = [d * p**j for d in ds for j in range(k + 1)]
        for e1 in ds:
            if 1 < e1 < e:
                a = w1(e1)
                if a:
                    b = w1(e // e1)
                    if b: res = padd(res, pmul(a, b))
        if len(f) == 1:
            (p, k), = f.items()
            c = (1 + eps(D, e)) * k  # (1+eps(e)) Lambda(e) log e = (1+eps) k log^2 p
            if c: res = padd(res, {(p, p): c})
        return res
    @lru_cache(maxsize=None)
    def T0(m): return T_def(D, m, factor(m) if m > 1 else {})[0]
    bad = []; cnt = 0
    for n in range(1, NMAX + 1):
        if math.gcd(n, abs(D)) != 1: continue
        fac = factor(n) if n > 1 else {}
        _, T1, T2 = T_def(D, n, fac)
        R1 = {}; R2 = {}
        # divisors e of n supported on <=2 primes
        divs = [1]
        for p, k in fac.items(): divs = [d * p**j for d in divs for j in range(k + 1)]
        for e in divs:
            if e == 1: continue
            t = T0(n // e)
            a = w1(e)
            if a: R1 = padd(R1, a, t)
            b = w2(e)
            if b: R2 = padd(R2, b, t)
        cnt += 1
        if T1 != R1: bad.append((n, 1, T1, R1))
        if T2 != R2: bad.append((n, 2, T2, R2))
    return cnt, bad

if __name__ == '__main__':
    for D in (-43, -163, -15, -23, -7):
        cnt, bad = run(D)
        print(f"D={D}: n tested={cnt} (n<={NMAX}, gcd(n,D)=1); mismatches (T1 or T2): {len(bad)}")
        for b in bad[:5]: print("  ", b)
        sys.stdout.flush()
