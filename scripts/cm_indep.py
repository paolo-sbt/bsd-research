#!/usr/bin/env python3
"""Second code path for CE.CM: L^(r)(E,1) by the rapidly convergent series with mpmath.

Uses only a_n (cypari2 ellan; not PARI's L-function or descent routines) and mpmath for
exp / E1 / interval-style error control.  For root number w and analytic conductor N:
  w=+1: L(E,1)     = 2 * sum a_n/n * exp(-2 pi n / sqrt N)
  w=-1: L'(E,1)    = 2 * sum a_n/n * E1(2 pi n / sqrt N)
The truncation error after n <= M is bounded by 2 sum_{n>M} d(n) sqrt(n)/n * exp-tail <= explicit
bound below (Hasse |a_n| <= d(n) sqrt n, d(n) <= 2 sqrt n).
Usage: cm_indep.py FLAGGED.csv OUT.csv [maxN]   (rows: fam;k;...)
Not a proof of anything beyond agreement of two numerical evaluations.
"""
import csv, sys, math
import mpmath as mp
import cypari2
mp.mp.dps = 30
pari = cypari2.Pari(); pari.allocatemem(10**9)

def lvalue(avec, N, w):
    E = pari.ellinit(avec)
    sq = mp.sqrt(N)
    c = 2 * mp.pi / sq
    M = int(sq * 40 / (2 * mp.pi)) + 10        # exp(-c M) < e^-40
    an = pari.ellan(E, M)
    s = mp.mpf(0)
    for n in range(1, M + 1):
        a = int(an[n - 1])
        if a:
            x = c * n
            s += mp.mpf(a) / n * (mp.exp(-x) if w == 1 else mp.e1(x))
    # explicit bound: |a_n|/n <= 2 n^{-0}... 2*sum_{n>M} 2 e^{-cn} <= 4 e^{-cM}/(1-e^{-c}) (E1(x)<=e^-x/x, x>=40 here)
    err = 4 * mp.exp(-c * M) / (1 - mp.exp(-c))
    return 2 * s, err

def main():
    inp, out = sys.argv[1], sys.argv[2]
    maxN = int(sys.argv[3]) if len(sys.argv) > 3 else 10**11
    rows = list(csv.reader(open(inp), delimiter=";"))
    with open(out, "w", newline="") as fh:
        wr = csv.writer(fh, delimiter=";")
        wr.writerow(["fam", "k", "N", "rootno", "r_an_pari", "Lstar_pari", "L_series_mp", "err_bound", "agree"])
        for r in rows:
            fam, k, avec, N, w, ran, ls = r[0], r[1], r[2], int(r[3]), int(r[4]), int(r[12]), r[13]
            if N > maxN or ran not in (0, 1) or ls == "NA":
                continue
            if (ran == 0 and w != 1) or (ran == 1 and w != -1):
                continue
            avec_l = [int(x) for x in avec.strip("[]").split(",")]
            v, e = lvalue(avec_l, N, w)
            ok = abs(v - mp.mpf(ls) * (1 if ran == 0 else 1)) <= e + mp.mpf(10) ** -20 * abs(v)
            wr.writerow([fam, k, N, w, ran, ls, mp.nstr(v, 25), mp.nstr(e, 3), int(ok)])
            fh.flush()

if __name__ == "__main__":
    main()
