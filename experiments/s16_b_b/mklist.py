#!/usr/bin/env python3
"""mklist.py IDXMAX_GOOD IDXMAX_MULT PMAX_MULT OUT [NMIN NMAX]
Builds the work list for pbsd.gp from curves_r2_N10k.txt: one record per curve,
[N, label, ainvs, tors, tam, reg, sha, [primes]], sorted by psi(N) = index of Gamma_0(N).
A prime p of good reduction is kept when p in {3,5,7,11,13} and psi(N)*(p+1) <= IDXMAX_GOOD;
a prime p || N is kept when 3 <= p <= PMAX_MULT and psi(N) <= IDXMAX_MULT. Additive primes are dropped."""
import sys
def factorint(n):
    f = {}; d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1; n //= d
        d += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
ig, im, pm, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
nmin = int(sys.argv[5]) if len(sys.argv) > 5 else 0
nmax = int(sys.argv[6]) if len(sys.argv) > 6 else 10**9
recs = []; nit = 0
for l in open("curves_r2_N10k.txt"):
    l = l.strip()
    if not l: continue
    N = int(l[1:].split(",")[0])
    if not (nmin <= N <= nmax): continue
    f = factorint(N); psi = N
    for q in f: psi = psi * (q + 1) // q
    ps = []
    for p in sorted(set([3, 5, 7, 11, 13]) | set(q for q in f if 3 <= q <= pm)):
        if N % p == 0:
            if f[p] == 1 and psi <= im and p <= pm: ps.append(p)
        elif p <= 13 and psi * (p + 1) <= ig: ps.append(p)
    if ps:
        recs.append((psi, N, l[:-1] + ",[" + ",".join(map(str, ps)) + "]]")); nit += len(ps)
recs.sort()
open(out, "w").write("\n".join(r[2] for r in recs) + "\n")
print(len(recs), "curves", nit, "items")
