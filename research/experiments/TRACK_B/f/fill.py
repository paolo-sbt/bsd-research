#!/usr/bin/env python3
"""Fills the rank-2 totals into REPORT.tpl and into the write-up (run inside research/experiments/TRACK_B/f
after analyze1.py / analyze2.py wrote summary_rank1.txt / summary_rank2.txt). usage: python3 fill.py R46_MINUTES"""
import re, sys
s2 = open('summary_rank2.txt').read().splitlines()
hdr = s2[0].replace('usable(>=3 nonzero)', 'usable').split()[1:]
rows = {l.split()[0]: dict(zip(hdr, map(int, l.split()[1:]))) for l in s2[1:] if l.split() and l.split()[0] in ('ok', 'ok_partial', 'hyp_N', 'hyp_N_partial', 'hyp_tam', 'hyp_tam_partial', 'hyp_surj', 'hyp_tors')}
ok = rows['ok']; okp = rows.get('ok_partial', {k: 0 for k in hdr})
tot = lambda k: sum(r[k] for r in rows.values())
for r in rows.values():
    assert r['bad_items'] == 0 or r is rows.get('hyp_tam') or r is rows.get('hyp_tam_partial'), r
assert tot('D0_fail') == 0 and tot('D2_fail') == 0 and tot('cov_fail') == 0 and tot('rhsB_mismatch') == 0
assert ok['D1_fail'] == 0 and okp['D1_fail'] == 0 and ok['bad(E,q)'] == 0 and okp['bad(E,q)'] == 0
evid = re.search(r'= ([0-9.]+)', [l for l in s2 if l.startswith('F2 evidence')][0]).group(1)
cal = [l for l in s2 if l.startswith('calibration')][0]
m = re.search(r'classes (\d+), residues (\d+), failing classes (\d+)', cal); assert m.group(3) == '0'
ncls = 0; nmax = 0; seen = set()
for fn in ('t2.txt', 't2_q.txt'):
    for l in open(fn):
        t = l.split()
        if t and t[0] == 'C' and (t[1], t[2]) not in seen: seen.add((t[1], t[2])); nmax = max(nmax, int(t[1]))
ncls = len(seen)
qlast = [l.split()[2] for l in open('t2_q.txt') if l.startswith('E ')][-1]
rep = {'@OKP@': ok['pairs(E,q)'] + okp['pairs(E,q)'], '@USABLE@': ok['usable'] + okp['usable'],
       '@NNZ@': ok['nonzero'] + okp['nonzero'], '@NZ@': ok['zero_ok'] + okp['zero_ok'], '@EVID@': int(float(evid)),
       '@F3RES@': m.group(2), '@F3CLS@': m.group(1), '@PRIMES@': tot('primes'), '@PP@': ok['prime_pairs'] + okp['prime_pairs'],
       '@QUADS@': tot('D2_quads'), '@QLAST@': qlast, '@PARTIAL@': sum(r['pairs(E,q)'] for k, r in rows.items() if k.endswith('_partial')),
       '@NMAX@': nmax, '@NCLS@': ncls, '@R46MIN@': sys.argv[1], '@SURJ@': '2601l, q = 5'}
def fill(txt):
    for k, v in rep.items(): txt = txt.replace(k, str(v))
    assert '@' not in txt, [x for x in re.findall(r'@\w+@', txt)]
    return txt
out = fill(open('REPORT.tpl').read())
out += "\n## Summary of the rank-1 tables (verbatim output of analyze1.py)\n\n```\n" + open('summary_rank1.txt').read() + "```\n"
out += "\n## Summary of the rank-2 tables (verbatim output of analyze2.py)\n\n```\n" + open('summary_rank2.txt').read() + "```\n"
open('REPORT.md', 'w').write(out)
w = '../../../s16/TRACK_B_F.md'
open(w, 'w').write(fill(open(w).read()))
print(rep)
