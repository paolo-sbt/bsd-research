#!/usr/bin/env python3
"""Independent check (no PARI) of the twisted modular-symbol sums S(d) of twist2_sums.c.

For E0 in {11a1,37a1,389a1,5077a1} and every fundamental discriminant d with 1<|d|<=DMAX_E
(gcd(d,N)=1) this recomputes L(E0^(d),1) from the rapidly convergent series
    L(E,1) = (1+w) * sum_{n>=1} a_n/n * exp(-2 pi n / sqrt(M)),   M = N d^2, w = root number,
with a_p(E0) by point counting in Python (own code), a_n(E0^(d)) = chi_d(n) a_n(E0), and compares it
with S(d): for S(d) != 0 the quotient L*sqrt|d|/|S| must be one constant per sign of d (it equals
Omega0^pm up to a fixed rational), and for S(d) = 0 with w = +1 the series must be 0 up to 1e-10.
Double precision (relative error far below 1e-9).  Output: JSON summary on stdout.
usage: python3 -I bsd-research/scripts/twist2_indep.py   (from the session folder)
"""
import json, math, sys
import numpy as np

CURVES = {11: ([0, -1, 1, -10, -20], 400), 37: ([0, 0, 1, -1, 0], 300),
          389: ([0, 1, 1, -2, 0], 150), 5077: ([0, 0, 1, -7, 6], 40)}

def kron(d, a):
    # Kronecker symbol (d|a), a > 0
    r = 1
    if d % 2 == 0 and a % 2 == 0:
        return 0
    while a % 2 == 0:
        a //= 2
        if d % 8 in (3, 5): r = -r
    n, m = d % a, a
    while n:
        while n % 2 == 0:
            n //= 2
            if m % 8 in (3, 5): r = -r
        n, m = m, n
        if n % 4 == 3 and m % 4 == 3: r = -r
        n %= m
    return r if m == 1 else 0

def primes_upto(n):
    s = np.ones(n + 1, bool); s[:2] = False
    for i in range(2, int(n ** .5) + 1):
        if s[i]: s[i * i::i] = False
    return np.nonzero(s)[0]

def ap_good(a, p):
    a1, a2, a3, a4, a6 = a
    if p == 2:
        cnt = 1
        for x in range(2):
            for y in range(2):
                if (y * y + a1 * x * y + a3 * y - x ** 3 - a2 * x * x - a4 * x - a6) % 2 == 0: cnt += 1
        return p + 1 - cnt
    b2 = a1 * a1 + 4 * a2; b4 = 2 * a4 + a1 * a3; b6 = a3 * a3 + 4 * a6
    x = np.arange(p, dtype=np.int64)
    g = (4 * x ** 3 + b2 * x * x + 2 * b4 * x + b6) % p
    sq = np.zeros(p, bool); sq[(x * x) % p] = True
    cnt = 1 + int(np.sum(np.where(g == 0, 1, np.where(sq[g], 2, 0))))
    return p + 1 - cnt

def an_table(a, N, w0, nmax):
    ps = primes_upto(nmax)
    apv = {}
    for p in ps:
        p = int(p)
        apv[p] = w0 if p == N else ap_good(a, p)
    an = np.zeros(nmax + 1, dtype=np.float64); an[1] = 1
    # multiplicative construction via smallest prime factor
    spf = np.zeros(nmax + 1, dtype=np.int64)
    for p in ps[::-1]: spf[p::p] = p     # ends with the smallest prime written last
    apw = {}
    for n in range(2, nmax + 1):
        p = int(spf[n]); m = n; k = 0
        while m % p == 0: m //= p; k += 1
        if (p, k) not in apw:
            if k == 1: apw[(p, 1)] = apv[p]
            elif p == N: apw[(p, k)] = apv[p] ** k
            else: apw[(p, k)] = apv[p] * apw[(p, k - 1)] - p * (apw[(p, k - 2)] if k > 2 else 1)
        an[n] = apw[(p, k)] * (an[m] if m > 1 else 1)
    return an

def fund_discs(dmax):
    sqf = np.ones(dmax + 1, bool)
    for p in range(2, int(dmax ** .5) + 1): sqf[p * p::p * p] = False
    out = []
    for m in range(2, dmax + 1):
        for s in (1, -1):
            d = s * m
            if d % 4 == 1 and sqf[m]: out.append(d)
            elif m % 4 == 0 and sqf[m // 4] and (s * (m // 4)) % 4 in (2, 3): out.append(d)
    return out

def main():
    res = {}
    for N, (a, dmax) in CURVES.items():
        # root numbers of E0 (a_N = w0 for prime conductor N): 11a1 +1, 37a1 -1, 389a1 +1, 5077a1 -1
        w0 = {11: 1, 37: -1, 389: 1, 5077: -1}[N]
        S = {}
        for line in open(f"bsd-research/data/twist2/cal_{N}.txt"):
            d, s = json.loads(line); S[d] = s
        nmax = int(10 * math.sqrt(N) * dmax * 1.0) + 100
        an = an_table(a, N, w0, nmax)
        ns = np.arange(1, nmax + 1)
        ratios = {1: [], -1: []}; zero_ok = 0; zero_bad = []; nz = 0; w_checked = 0
        for d in fund_discs(dmax):
            if d % N == 0 or d not in S: continue
            chi = np.array([kron(d, int(n)) for n in ns], dtype=np.float64)
            w = w0 * (kron(d, N) * (1 if d > 0 else -1))      # chi_d(-N) = sign(d) * (d|N)
            M = N * d * d
            Ls = 2 * np.sum(an[1:] * chi / ns * np.exp(-2 * math.pi * ns / math.sqrt(M))) if w == 1 else 0.0
            if w == -1:
                if S[d] != 0: zero_bad.append(d)
                continue
            if S[d] == 0:
                (zero_bad.append(d) if abs(Ls) > 1e-9 else None); zero_ok += abs(Ls) <= 1e-9
            else:
                nz += 1; ratios[1 if d > 0 else -1].append(Ls * math.sqrt(abs(d)) / abs(S[d]))
        res[N] = {"dmax": dmax, "n_S_eq_0_confirmed_by_series": int(zero_ok), "n_S_ne_0": nz, "bad": zero_bad,
                  "ratio_plus_min_max": [min(ratios[1]), max(ratios[1])] if ratios[1] else None,
                  "ratio_minus_min_max": [min(ratios[-1]), max(ratios[-1])] if ratios[-1] else None}
        for sg in (1, -1):
            r = ratios[sg]
            if r and (max(r) - min(r)) > 1e-8 * abs(r[0]): res[N].setdefault("ratio_not_constant", []).append(sg)
        print(N, json.dumps(res[N]), file=sys.stderr)
    print(json.dumps(res, indent=1))

main()
