# A3 post-processing: combine a3_pet_<tag>.txt and a3_lam_D<|D|>_<tag>.txt into b0, b2 and identify rationals.
# usage: python3 a3_post.py <|D|> <tag1,tag2,...>      (tags: a,b for the full run; test for smoke runs)
import sys, os
from fractions import Fraction
from mpmath import mp, mpf, pi, sqrt
mp.dps = 38
HERE = os.path.dirname(os.path.abspath(__file__))
def num(s): return mpf(s.strip().replace(' E', 'e').replace('E', 'e'))
def vec(s):
    s = s.strip().lstrip('[').rstrip(']')
    return [num(x) for x in s.split(',')]
def parse(path):
    out = {}
    for line in open(path):
        head, an, res, ms = [x.strip() for x in line.split('|')]
        j, i, deg = [int(x) for x in head.split()]
        r = vec(res) if res.startswith('[') else [num(res)]
        out[(j, i)] = (deg, vec(an), r)
    return out
def ident(x, H, tol=mpf(10)**-30):
    """best rational p/q with max(|p|,q)<H agreeing to tol, else None"""
    fr = Fraction(int(x.man)) * Fraction(2) ** int(x.exp) if x != 0 else Fraction(0)
    f = fr.limit_denominator(H)
    if max(abs(f.numerator), f.denominator) < H and abs(x - mpf(f.numerator) / f.denominator) < tol: return f
    return None
def main(Dabs, tags):
    pet, lam = {}, {}
    for t in tags:
        pet.update({k: v for k, v in parse(os.path.join(HERE, f'a3_pet_{t}.txt')).items()})
        lam.update({k: v for k, v in parse(os.path.join(HERE, f'a3_lam_D{Dabs}_{t}.txt')).items()})
    keys = sorted(set(pet) & set(lam))
    print(f"D=-{Dabs}: embedded eigenforms with both pet and lam data: {len(keys)} (full run needs 32)")
    mism = max(max(abs(x - y) for x, y in zip(pet[k][1], lam[k][1])) for k in keys)
    print(f"max |a_m(pet file) - a_m(lam file)|, m<=40: {mp.nstr(mism,3)}")
    L1 = max(abs(lam[k][2][1]) for k in keys)
    print(f"max |Lambda'(g/K,1)| over the {len(keys)} forms: {mp.nstr(L1,5)}   (Lambda'' scale: {mp.nstr(max(abs(lam[k][2][2]) for k in keys),5)})")
    b0, b2 = [], []
    for m in range(1, 41):
        b0.append(sum(lam[k][2][0] * lam[k][1][m - 1] / pet[k][2][0] for k in keys))
        b2.append(sum(lam[k][2][2] * lam[k][1][m - 1] / pet[k][2][0] for k in keys))
    fn = os.path.join(HERE, f'a3_b_D{Dabs}.txt')
    with open(fn, 'w') as f:
        f.write(f"# D=-{Dabs}; forms used: {len(keys)}; m b0(m) b2(m)\n")
        for m in range(1, 41): f.write(f"{m} {mp.nstr(b0[m-1],38)} {mp.nstr(b2[m-1],38)}\n")
    scale0 = max(abs(x) for x in b0)
    zero = lambda x: abs(x) < mpf(10)**-30 * max(scale0, 1)
    nz = [m for m in range(1, 41) if not zero(b0[m - 1])]
    if not nz:
        print("all b0(m), m<=40, vanish to 1e-30 on the forms used"); return b0, b2
    m0 = nz[0]
    print(f"m0 = {m0}, b0(m0) = {mp.nstr(b0[m0-1],38)}")
    allrat = True; rats = {}
    for m in range(1, 41):
        if zero(b0[m - 1]): rats[m] = Fraction(0); continue
        r = ident(b0[m - 1] / b0[m0 - 1], 10**6)
        rats[m] = r
        if r is None: allrat = False
    print("b0(m)/b0(m0) rational (height<1e6, 1e-30):", allrat)
    print(" ", {m: (str(r) if r is not None else 'NOT RATIONAL') for m, r in rats.items()})
    c = b0[m0 - 1] * pi**2 / sqrt(Dabs)
    print("b0(m0) pi^2 |D|^(-1/2) =", mp.nstr(c, 38), " rational (height<1e6):", ident(c, 10**6))
    for (a, bb) in [(0,0),(1,0),(-1,0),(2,0),(-2,0),(2,1),(2,-1),(-2,1),(-2,-1),(1,1),(1,-1),(-1,1),(-1,-1),(0,1),(0,-1),(4,0),(4,1),(-4,0),(-4,-1)]:
        c = b0[m0 - 1] * pi**a * sqrt(Dabs)**bb
        r = ident(c, 10**6)
        if r is not None: print(f"  b0(m0)*pi^{a}*|D|^({bb}/2) = {r}")
    return b0, b2
if __name__ == '__main__':
    main(int(sys.argv[1]), sys.argv[2].split(','))
