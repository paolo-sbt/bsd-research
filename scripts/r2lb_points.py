#!/usr/bin/env python3
"""Certified independence modulo torsion of table points, conductors N < 10^4.

For each isogeny class with at least two table generators (curve 1 of the class; points from
the generators table data/external/data/elldata/ell0..ell9, a-invariants cross-checked with
allbsd.00000-09999), with points P_1..P_k:

  (a) each P_i satisfies the Weierstrass equation exactly (rational arithmetic);
  (b) a prime l is chosen with E(Q)[l] = 0, certified by a prime p != l of good reduction
      with l not dividing #E(F_p) (E(Q)[l] injects into E(F_p) for good p != l);
  (c) for every non-zero v in F_l^k with first non-zero entry 1, a prime p of good reduction
      (p not dividing the discriminant of the model nor the denominators of the P_i) with
      l | n_p = #E(F_p) and (n_p / l) * (sum v_i P_i mod p) != O.

  Lemma (proved in the draft): (b) and (c) imply that P_1..P_k are Z-independent modulo
  E(Q)_tors, so rank E(Q) >= k.

All arithmetic in (a)-(c) is exact and independent of PARI; PARI is used only to read the
generators file and for the cross-check of #E(Q)_tors (elltors) with the allbsd value.

Usage (from bsd-research/): python3 scripts/r2lb_points.py [NMAX]
  -> data/r2lb/points.csv (written as .part, renamed when complete)
"""
import csv, os, sys
from fractions import Fraction
import cypari2

ALLBSD = "data/external/ecdata/allbsd.00000-09999"
ELLDIR = "data/external/data/elldata"
FIELDS = ["label", "conductor", "ainvs", "k", "points", "on_curve", "torsion_allbsd",
          "torsion_elltors", "ell", "ell_torsion_free_prime", "witnesses", "status"]


def primes_upto(n):
    s = bytearray([1]) * (n + 1); s[0] = s[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


PRIMES = primes_upto(20000)


def disc(a):
    a1, a2, a3, a4, a6 = a
    b2 = a1 * a1 + 4 * a2; b4 = 2 * a4 + a1 * a3; b6 = a3 * a3 + 4 * a6
    b8 = a1 * a1 * a6 + 4 * a2 * a6 - a1 * a3 * a4 + a2 * a3 * a3 - a4 * a4
    return -b2 * b2 * b8 - 8 * b4 ** 3 - 27 * b6 * b6 + 9 * b2 * b4 * b6


def on_curve(a, P):
    a1, a2, a3, a4, a6 = a
    x, y = P
    return y * y + a1 * x * y + a3 * y == x ** 3 + a2 * x * x + a4 * x + a6


def count_points(a, p):
    """#E(F_p) for the reduction of the integral model (p odd, good reduction)."""
    a1, a2, a3, a4, a6 = [c % p for c in a]
    n = 1  # point at infinity
    e = (p - 1) // 2
    for x in range(p):
        d = ((a1 * x + a3) ** 2 + 4 * (x ** 3 + a2 * x * x + a4 * x + a6)) % p
        if d == 0:
            n += 1
        elif pow(d, e, p) == 1:
            n += 2
    return n


def add(a, P, Q, p):
    """Group law on y^2 + a1 xy + a3 y = x^3 + a2 x^2 + a4 x + a6 over F_p; None = O."""
    if P is None:
        return Q
    if Q is None:
        return P
    a1, a2, a3, a4, a6 = a
    x1, y1 = P; x2, y2 = Q
    if x1 == x2:
        if (y1 + y2 + a1 * x2 + a3) % p == 0:
            return None
        lam = (3 * x1 * x1 + 2 * a2 * x1 + a4 - a1 * y1) * pow(2 * y1 + a1 * x1 + a3, -1, p) % p
    else:
        lam = (y2 - y1) * pow(x2 - x1, -1, p) % p
    nu = (y1 - lam * x1) % p
    x3 = (lam * lam + a1 * lam - a2 - x1 - x2) % p
    y3 = (-(lam + a1) * x3 - nu - a3) % p
    return (x3, y3)


def mul(a, n, P, p):
    R = None
    while n > 0:
        if n & 1:
            R = add(a, R, P, p)
        P = add(a, P, P, p)
        n >>= 1
    return R


def reduce_pt(P, p):
    x, y = P
    return (x.numerator * pow(x.denominator, -1, p) % p, y.numerator * pow(y.denominator, -1, p) % p)


def vectors(l, k):
    """Non-zero vectors of F_l^k with first non-zero coordinate 1."""
    out = []
    for i in range(k):
        def rec(prefix):
            if len(prefix) == k:
                out.append(tuple(prefix)); return
            for c in range(l):
                rec(prefix + [c])
        rec([0] * i + [1])
    return out


def certify(a, pts, tors):
    D = disc(a)
    dens = 1
    for x, y in pts:
        dens *= x.denominator * y.denominator
    good = [p for p in PRIMES if p > 3 and D % p and dens % p]
    cache = {}

    def np_(p):
        if p not in cache:
            cache[p] = count_points(a, p)
        return cache[p]

    for l in (2, 3, 5, 7, 11, 13):
        if tors % l == 0:
            continue
        tf = next((p for p in good[:400] if p != l and np_(p) % l), None)
        if tf is None:
            continue
        wit = []
        ok = True
        for v in vectors(l, len(pts)):
            found = None
            for p in good[:1500]:
                n = np_(p)
                if n % l:
                    continue
                am = [c % p for c in a]
                S = None
                for vi, P in zip(v, pts):
                    if vi:
                        S = add(am, S, mul(am, vi, reduce_pt(P, p), p), p)
                if mul(am, n // l, S, p) is not None if S is not None else False:
                    found = p
                    break
            if found is None:
                ok = False
                break
            wit.append("".join(map(str, v)) + ":" + str(found))
        if ok:
            return l, tf, wit
    return None, None, []


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 9999
    p = cypari2.Pari()
    p.allocatemem(64 * 10**6, 512 * 10**6)
    gens = {}
    for i in range(10):
        data = p(f'read("{ELLDIR}/ell{i}")')
        for blk in data:
            for ent in list(blk)[1:]:
                lab = str(ent[0])
                gens[lab] = ([int(c) for c in ent[1]],
                             [(Fraction(str(P[0])), Fraction(str(P[1]))) for P in ent[2]])
    outdir = os.environ.get("R2LB_OUT", "data/r2lb")
    os.makedirs(outdir, exist_ok=True)
    final = f"{outdir}/points.csv"
    part = final + ".part"
    with open(part, "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=FIELDS)
        wr.writeheader()
        for line in open(ALLBSD):
            f = line.split()
            N, c, num = int(f[0]), f[1], int(f[2])
            if num != 1 or N > nmax:
                continue
            lab = f"{N}{c}1"
            a = [int(t) for t in f[3].strip("[]").split(",")]
            ga, pts = gens[lab]
            assert ga == a, lab
            if len(pts) < 2:
                continue
            tors = int(f[5])
            et = int(p.elltors(p.ellinit(a))[0])
            onc = all(on_curve(a, P) for P in pts)
            l, tf, wit = certify(a, pts, tors) if onc and et == tors else (None, None, [])
            st = "ok" if (onc and et == tors and l) else "fail"
            wr.writerow({"label": lab, "conductor": N, "ainvs": f[3], "k": len(pts),
                         "points": ";".join(f"({x},{y})" for x, y in pts), "on_curve": int(onc),
                         "torsion_allbsd": tors, "torsion_elltors": et, "ell": l or "",
                         "ell_torsion_free_prime": tf or "", "witnesses": " ".join(wit),
                         "status": st})
            fh.flush()
    os.replace(part, final)
    rows = list(csv.DictReader(open(final)))
    print("classes with k>=2:", len(rows), "ok:", sum(r["status"] == "ok" for r in rows))


if __name__ == "__main__":
    main()
