# A0: Lemma T check. Exact integer coefficients of monomials in log p.
import sys, math
import numpy as np
NMAX = 10**5
def jacobi(a, n):
    a %= n; r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: r = -r
        a %= n
    return r if n == 1 else 0
def eps(D, d):  # Kronecker (D/d), D odd fund. disc, d>=1
    r = 1
    while d % 2 == 0:
        d //= 2
        r *= 1 if D % 8 in (1, 7) else -1
    return r * jacobi(D, d)
# smallest prime factor sieve
spf = list(range(NMAX + 1))
for i in range(2, int(NMAX**0.5) + 1):
    if spf[i] == i:
        for j in range(i*i, NMAX + 1, i):
            if spf[j] == j: spf[j] = i
def factor(n):
    f = {}
    while n > 1:
        p = spf[n]; f[p] = f.get(p, 0) + 1; n //= p
    return f
def T_def(D, n, fac):
    """exact coefficients: dict monomial->int for T0,T1,T2 from the definition"""
    ps = sorted(fac)
    T0 = 0; T1 = {}; T2 = {}
    # enumerate divisors by exponent vectors
    exps = [range(fac[p] + 1) for p in ps]
    def rec(i, d, e):
        nonlocal T0
        if i == len(ps):
            ev = eps(D, d)
            T0 += ev
            c = [fac[p] - 2*e[j] for j, p in enumerate(ps)]
            for j, p in enumerate(ps):
                T1[(p,)] = T1.get((p,), 0) + ev*c[j]
                for k in range(j, len(ps)):
                    q = ps[k]
                    w = 1 if k == j else 2
                    T2[(p, q)] = T2.get((p, q), 0) + w*ev*c[j]*c[k]
            return
        p = ps[i]
        for a in exps[i]:
            rec(i+1, d*p**a, e + [a])
    rec(0, 1, [])
    T1 = {k: v for k, v in T1.items() if v}; T2 = {k: v for k, v in T2.items() if v}
    return T0, T1, T2
def T0_def(D, n):
    return T_def(D, n, factor(n))[0] if n > 1 else 1
def check(D):
    bad = []; cnt = 0
    for n in range(1, NMAX + 1):
        if math.gcd(n, abs(D)) != 1: continue
        fac = factor(n) if n > 1 else {}
        T0, T1, T2 = T_def(D, n, fac)
        I = [p for p in fac if eps(D, p) == -1 and fac[p] % 2 == 1]
        # (a)
        pred0 = 0 if I else math.prod(fac[p] + 1 for p in fac if eps(D, p) == 1)
        if T0 != pred0: bad.append((n, 'a', T0, pred0))
        # (b)
        if len(I) == 1:
            p = I[0]; m = n // p**fac[p]
            pred1 = {(p,): (fac[p] + 1) * T0_def(D, m)}
        else: pred1 = {}
        pred1 = {k: v for k, v in pred1.items() if v}
        if T1 != pred1: bad.append((n, 'b', T1, pred1))
        # (c)
        if len(I) == 2:
            p, q = sorted(I); m = n // (p**fac[p] * q**fac[q])
            pred2 = {(p, q): 2*(fac[p]+1)*(fac[q]+1)*T0_def(D, m)}
        elif len(I) == 0:
            pred2 = {}
            for p in fac:
                cp = sum(eps(D, p)**j * (fac[p]-2*j)**2 for j in range(fac[p]+1))
                m = n // p**fac[p]
                v = cp * T0_def(D, m)
                if v: pred2[(p, p)] = v
        else: pred2 = {}
        pred2 = {k: v for k, v in pred2.items() if v}
        if T2 != pred2: bad.append((n, 'c', T2, pred2))
        cnt += 1
    return cnt, bad
if __name__ == '__main__':
    for D in (-43, -163, -15, -23):
        cnt, bad = check(D)
        print(f"D={D}: n tested={cnt} (n<={NMAX}, gcd(n,D)=1); violations of (a),(b),(c): {len(bad)}")
        for b in bad[:5]: print("  ", b)
        sys.stdout.flush()
