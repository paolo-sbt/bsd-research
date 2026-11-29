#!/usr/bin/env python3
"""Summary of the twist searches for the prime-level curves given as arguments (bsd-research/data/twist2x/N/P_i.txt).
Checks: every block has S_i and P_i with equal line counts, the set of d equals the independently enumerated set of
fundamental discriminants with 10^5 <= |d| < 10^6, N not dividing d. Prints status counts, flags, largest Sha_an."""
import sys, os, collections, json
E = os.environ.get
BASE, WIDTH, NB, TAG = int(E('BASE', 100000)), int(E('WIDTH', 10000)), int(E('NB', 90)), E('TAG', '')
def fund(d):
    m = abs(d)
    def sqf(n):
        p = 2
        while p * p <= n:
            if n % (p * p) == 0: return False
            p += 1
        return True
    if d % 4 == 1: return sqf(m)
    if d % 4 == 0:
        q = d // 4
        return q % 4 in (2, 3) and sqf(abs(q))
    return False
def expected(N, lo, hi):
    sq = bytearray([1]) * (hi + 1)
    p = 2
    while p * p <= hi:
        for j in range(p * p, hi + 1, p * p): sq[j] = 0
        p += 1
    out = set()
    for m in range(lo, hi):
        for d in (m, -m):
            r = d % 4
            ok = sq[m] if r == 1 else (m % 4 == 0 and sq[m // 4] and ((d // 4) % 4 in (2, 3)))
            if ok and d % N: out.add(d)
    return out
res = {}
for N in sys.argv[1:]:
    D = f"bsd-research/data/twist2x/{N}{TAG}"
    st = collections.Counter(); flags = collections.Counter(); ds = set(); big = 0; ge16 = 0; missing = []
    for i in range(NB):
        P, S = f"{D}/P_{i}.txt", f"{D}/S_{i}.txt"
        if not (os.path.exists(P) and os.path.exists(S)): missing.append(i); continue
        pl = open(P).read().split("\n"); pl = [l for l in pl if l]
        sl = [l for l in open(S).read().split("\n") if l]
        if len(pl) != len(sl): missing.append(i); continue
        for l in pl:
            f = l.split()
            ds.add(int(f[0])); st[f[3]] += 1
            fl = [x for x in l.split("flag=")[1].split(" LO=")[0].split(" ") if x and x != "-"] if "flag=" in l else []
            for x in fl: flags[x] += 1
            if f[3] == "r0_ok_square":
                sh = int(f[4]); big = max(big, sh); ge16 += sh >= 16
    exp = expected(int(N), BASE, BASE + NB * WIDTH)
    cov = ds == exp if not missing else None
    res[N] = dict(blocks_missing=missing, status=dict(st), flags=dict(flags), largest_sha=big, sha_ge16=ge16,
                  n=len(ds), coverage_exact=cov)
print(json.dumps(res, indent=1))
