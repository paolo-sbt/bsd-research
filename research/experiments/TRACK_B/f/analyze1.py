#!/usr/bin/env python3
"""Track B (f): summary of the rank-1 table (F1) and recognition of the constant (F3).
usage: python3 analyze1.py NCALIB file1 [file2 ...]   (run inside research/experiments/TRACK_B/f)"""
import sys, math
from fractions import Fraction
from collections import defaultdict
ncal = int(sys.argv[1]); fns = sys.argv[2:]; fn = fns[0]
inp = {}
for line in open('in_rank1.txt'):
    v = eval(line)
    inp[(v[0], v[1])] = v
def disc(a):
    a1, a2, a3, a4, a6 = a
    b2 = a1*a1+4*a2; b4 = 2*a4+a1*a3; b6 = a3*a3+4*a6
    b8 = a1*a1*a6+4*a2*a6-a1*a3*a4+a2*a3*a3-a4*a4
    return -b2*b2*b8-8*b4**3-27*b6*b6+9*b2*b4*b6
S = {}; order = []; items = defaultdict(list); warn = []
for line in (l for f in fns for l in open(f)):
    t = line.split()
    if not t: continue
    if t[0] == 'S':
        k = (int(t[1]), t[2]); q = int(t[3])
        if inp[k][4] % q == 0: t[4] = 'hyp_tors'
        S[(k, q)] = dict(st=t[4], nit=int(t[5]), nnz=int(t[6]), nz=int(t[7]), nbad=int(t[8]), c=int(t[9]))
        if k not in order: order.append(k)
    elif t[0] == 'I':
        items[((int(t[1]), t[2]), int(t[3]))].append(t[4:])
    elif t[0] == 'C' and 'NOBASIS' not in line:
        for q in (5, 7, 11, 13, 17, 19, 23): items.pop(((int(t[1]), t[2]), q), None)   # a class computed twice: keep the last run
    elif t[0] in 'WX' or 'NOBASIS' in line:
        warn.append(line.strip())
# F1 counts
st = defaultdict(lambda: [0, 0, 0, 0, 0])
logp = 0.0; f0 = [0, 0]
for (k, q), s in S.items():
    a = st[s['st']]; a[0] += 1; a[1] += s['nnz']; a[2] += s['nz']; a[3] += s['nbad']; a[4] += (s['nbad'] > 0)
    if s['st'] == 'ok':
        if s['nnz'] > 1: logp += (s['nnz']-1)*math.log10(q-1)
        for it in items[(k, q)]:
            if it[5] == '1':
                f0[0] += 1
print("status pairs nonzero_items zero_ok bad_items bad_pairs")
for s, a in sorted(st.items()): print(s, *a)
print("F1 evidence: -log10(chance) over ok pairs = %.1f ; F0 items (q^2 | l-1) in ok pairs: %d" % (logp, f0[0]))
n_cls = len(order); usable = sum(1 for s in S.values() if s['st'] == 'ok' and s['nnz'] >= 2)
print("classes: %d ; ok pairs with >= 2 nonzero items: %d ; ok pairs with no admissible prime: %d" % (n_cls, usable, sum(1 for s in S.values() if s['st'] == 'ok' and s['nit'] == 0)))
print("warnings:", len(warn)); [print("  ", w) for w in warn[:20]]
# F3: reconstruct C from residues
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
tab = defaultdict(int); rows = []; nq_hist = defaultdict(int)
for idx, k in enumerate(order):
    v = inp[k]; tors, tam, sha = v[4], v[5], round(v[7]); sg = 1 if disc(v[2]) > 0 else -1
    res = [(q, S[(k, q)]['c']) for q in (5, 7, 11, 13, 17, 19, 23) if (k, q) in S and S[(k, q)]['st'] == 'ok' and S[(k, q)]['c'] >= 0 and S[(k, q)]['nbad'] == 0]
    base = Fraction(sha*tam, tors*tors)
    cand = base*(1 if sg > 0 else Fraction(1, 2))
    okc = all((cand.numerator*pow(cand.denominator, -1, q)) % q == r for q, r in res)
    nq_hist[len(res)] += 1
    C = None
    if len(res) >= 3:
        x, m = crt(res); C = ratrec(x, m)
    rows.append((idx, k, sg, tors, tam, sha, res, C, cand, okc))
    tab[(sg, str(C/base) if C is not None else 'n/a', okc, 'calib' if idx < ncal else 'test')] += 1
print("F3 table: (sign disc, recognised C/(Sha*Tam/tors^2), frozen candidate matches all residues, set) -> curves")
for kk, n in sorted(tab.items(), key=str): print("  ", kk, n)
tot = sum(len(r[6]) for r in rows if r[0] >= ncal); bad = [r for r in rows if not r[9]]
print("frozen candidate C_1 = Sha*Tam/tors^2 * (1 if disc>0 else 1/2): residues tested after calibration: %d ; curves failing: %d" % (tot, len(bad)))
for r in bad[:30]: print("   FAIL", r[1], "disc sign", r[2], "tors,tam,sha", r[3:6], "residues", r[6], "recognised", r[7], "candidate", r[8])
logp3 = sum(math.log10(q) for r in rows if r[0] >= ncal for q, _ in r[6])
print("F3 evidence after calibration: -log10(chance) = %.1f" % logp3)
with open(fn.replace('.txt', '_constants.tsv'), 'w') as f:
    f.write("N\tclass\tdisc_sign\ttors\ttam\tsha\tresidues(q:c1)\trecognised_C1\tcandidate\tmatch\n")
    for r in rows: f.write("%d\t%s\t%d\t%d\t%d\t%d\t%s\t%s\t%s\t%d\n" % (r[1][0], r[1][1], r[2], r[3], r[4], r[5], ",".join("%d:%d" % x for x in r[6]), r[7], r[8], r[9]))
# controls: behaviour of the pairs violating one hypothesis
ctl = defaultdict(lambda: defaultdict(int))
for (k, q), s in S.items():
    if s['st'] == 'ok': continue
    v = inp[k]; tors, tam, sha = v[4], v[5], round(v[7]); sg = 1 if disc(v[2]) > 0 else -1
    a = ctl[s['st']]; a['pairs'] += 1
    its = items[(k, q)]
    alld0 = all(it[2] == '0' for it in its); a['all_delta_zero'] += alld0
    a['constant_ratio(>=2 nonzero)'] += (s['nbad'] == 0 and s['nnz'] >= 2)
    a['nonconstant_or_zero_mismatch'] += (s['nbad'] > 0)
    if tors % q:
        cand = Fraction(sha*tam, tors*tors)*(1 if sg > 0 else Fraction(1, 2))
        cq = (cand.numerator*pow(cand.denominator, -1, q)) % q
        if s['c'] >= 0 and s['nbad'] == 0: a['c1_equals_candidate'] += (s['c'] == cq); a['c1_differs'] += (s['c'] != cq)
        if cq == 0: a['candidate_is_0_mod_q'] += 1; a['candidate_0_and_all_delta_zero'] += alld0
print("controls (pairs violating one hypothesis):")
for s, a in sorted(ctl.items()): print("  ", s, dict(a))
