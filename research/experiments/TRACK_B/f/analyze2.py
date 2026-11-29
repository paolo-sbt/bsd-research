#!/usr/bin/env python3
"""Track B (f): summary of the rank-2 tables (F2, recheck of D0/D1/D2) and of the constant c_2 (F3).
usage: python3 analyze2.py file1 [file2 ...]   (run inside research/experiments/TRACK_B/f)"""
import sys, math
from fractions import Fraction
from collections import defaultdict
inp = {}
for line in open('in_rank2.txt'):
    v = eval(line); inp[(v[0], v[1])] = v
def disc(a):
    a1, a2, a3, a4, a6 = a
    b2 = a1*a1+4*a2; b4 = 2*a4+a1*a3; b6 = a3*a3+4*a6
    b8 = a1*a1*a6+4*a2*a6-a1*a3*a4+a2*a3*a3-a4*a4
    return -b2*b2*b8-8*b4**3-27*b6*b6+9*b2*b4*b6
S = {}; order = []; warn = []; P = defaultdict(list); L = defaultdict(list)
for fn in sys.argv[1:]:
    for line in open(fn):
        t = line.split()
        if not t: continue
        k = (int(t[1]), t[2]) if t[0] in 'SPL' else None
        if t[0] == 'S':
            if inp[k][4] % int(t[3]) == 0: t[4] = 'hyp_tors'
            S[(k, int(t[3]))] = dict(st=t[4], n=int(t[5]), np=int(t[6]), nnz=int(t[7]), nz=int(t[8]), nbad=int(t[9]), c=int(t[10]), nq=int(t[11]), qf=int(t[12]), d0f=int(t[13]), d1f=int(t[14]))
            if k not in order: order.append(k)
        elif t[0] == 'P': P[(k, int(t[3]))].append([int(x) for x in t[4:]])
        elif t[0] == 'L': L[(k, int(t[3]))].append([int(x) for x in t[4:]])
        elif t[0] == 'C' and 'NOBASIS' not in line:
            qs = (11, 13) if 'cal' in fn else (5, 7)
            for q in qs: P.pop(((int(t[1]), t[2]), q), None); L.pop(((int(t[1]), t[2]), q), None)   # class computed twice: keep the last run
        elif t[0] in 'WX' or 'NOBASIS' in line: warn.append(line.strip())
st = defaultdict(lambda: defaultdict(int)); logp = 0.0; logpD2 = 0.0
for (k, q), s in S.items():
    a = st[s['st']]
    a['pairs(E,q)'] += 1; a['usable(>=3 nonzero)'] += (s['nnz'] >= 3); a['prime_pairs'] += s['np']; a['nonzero'] += s['nnz']; a['zero_ok'] += s['nz']
    a['bad_items'] += s['nbad']; a['bad(E,q)'] += (s['nbad'] > 0); a['primes'] += s['n']; a['D0_fail'] += s['d0f']; a['D1_fail'] += s['d1f']; a['D2_quads'] += s['nq']; a['D2_fail'] += s['qf']
    # internal checks: basis-free form equals u1 u2 det^2 ; covariance flag
    for p in P[(k, q)]:
        # p = l1 l2 delta det ratio rhsB ; basis-free right-hand side must equal u1 u2 det^2 = delta/ratio
        if p[4] > 0: a['rhsB_mismatch'] += ((p[5]*p[4]) % q != p[2] % q)
        else: a['rhsB_mismatch'] += ((p[3] == 0) != (p[5] == 0))
    for l in L[(k, q)]:
        a['cov_fail'] += (l[-1] != 1); a['F0_primes'] += l[7]
    if s['st'] == 'ok' and s['nnz'] > 1: logp += (s['nnz']-1)*math.log10(q-1)
keys = ['pairs(E,q)', 'usable(>=3 nonzero)', 'primes', 'prime_pairs', 'nonzero', 'zero_ok', 'bad_items', 'bad(E,q)', 'D0_fail', 'D1_fail', 'D2_quads', 'D2_fail', 'cov_fail', 'rhsB_mismatch', 'F0_primes']
print("status", *keys)
for s, a in sorted(st.items()): print(s, *[a[x] for x in keys])
print("F2 evidence: -log10(chance) over ok pairs (E,q) = %.1f" % logp)
print("warnings:", len(warn)); [print("  ", w) for w in warn[:20]]
# F3 (r=2)
def crt(res):
    x, m = 0, 1
    for q, r in res:
        while x % q != r: x += m
        m *= q
    return x, m
def ratrec(x, m):
    B = math.isqrt(m//2)
    r0, r1, s0, s1 = m, x, 0, 1
    while r1 > B: qq = r0//r1; r0, r1 = r1, r0-qq*r1; s0, s1 = s1, s0-qq*s1
    if s1 == 0 or abs(s1) > B or math.gcd(r1, abs(s1)) != 1: return None
    return Fraction(r1, s1)
tab = defaultdict(int); rows = []
for idx, k in enumerate(order):
    v = inp[k]; tors, tam, sha = v[4], v[5], round(v[7]); sg = 1 if disc(v[2]) > 0 else -1
    res = [(q, S[(k, q)]['c']) for q in (5, 7, 11, 13, 17) if (k, q) in S and S[(k, q)]['st'] == 'ok' and S[(k, q)]['c'] >= 0 and S[(k, q)]['nbad'] == 0]
    base = Fraction(sha*tam, tors*tors)
    cand = -base*(1 if sg > 0 else Fraction(1, 2))
    okc = all((cand.numerator*pow(cand.denominator, -1, q)) % q == r for q, r in res)
    C = None
    if len(res) >= 3:
        x, m = crt(res); C = ratrec(x, m)
    rows.append((idx, k, sg, tors, tam, sha, res, C, cand, okc))
    tab[(sg, str(C/base) if C is not None else 'n/a(<3 q)', okc)] += 1
print("F3 (r=2) table: (sign disc, recognised C_2/(Sha*Tam/tors^2), candidate -Sha*Tam/tors^2*(1 or 1/2) matches all residues) -> curves")
for kk, n in sorted(tab.items(), key=str): print("  ", kk, n)
bad = [r for r in rows if not r[9]]
NC = 30
print("calibration (first %d classes): residues %d ; after freezing (classes %d+): classes %d, residues %d, failing classes %d, -log10(chance) = %.1f" % (NC, sum(len(r[6]) for r in rows if r[0] < NC), NC+1, sum(1 for r in rows if r[0] >= NC and r[6]), sum(len(r[6]) for r in rows if r[0] >= NC), len([r for r in bad if r[0] >= NC]), sum(math.log10(q) for r in rows if r[0] >= NC for q, _ in r[6])))
for r in bad[:30]: print("   FAIL", r[1], "disc sign", r[2], "tors,tam,sha", r[3:6], "residues", r[6], "recognised", r[7], "candidate", r[8])
with open('t2_constants.tsv', 'w') as f:
    f.write("N\tclass\tdisc_sign\ttors\ttam\tsha\tresidues(q:c2)\trecognised_C2\tcandidate\tmatch\n")
    for r in rows: f.write("%d\t%s\t%d\t%d\t%d\t%d\t%s\t%s\t%s\t%d\n" % (r[1][0], r[1][1], r[2], r[3], r[4], r[5], ",".join("%d:%d" % x for x in r[6]), r[7], r[8], r[9]))
