#!/usr/bin/env python3
"""Completeness of Cremona's isogeny-class list for conductors N < 10^4 (modular symbols).

For each level N in the shard, with M^+ = msinit(N, 2, 1) (plus quotient of weight-2
modular symbols for Gamma_0(N)) and the primes q_1 < q_2 < ... not dividing N:

  Expected multiplicities.  For every table isogeny class E of conductor M | N (curve 1 of
  the class, from allbsd.00000-09999) the newform f_E of level M (modularity) occurs in the
  cuspidal part of M^+ (+) Q, which is isomorphic as a module over the Hecke operators T_q,
  q not dividing N, to S_2(Gamma_0(N)), with multiplicity sigma_0(N/M) (Atkin-Lehner).

  Splitting over F_l, l = 2^31 - 1 (any prime l is sound: a reduction mod l can only enlarge
  kernels and root multiplicities, which can only prevent a branch from closing).  Branches are F_l-subspaces K together with the table
  classes whose a_q agree with the integers chosen so far.  A branch K at depth r is split by
  T_{q_{r+1}} into K_a = K ker((T_q - a) K) for the integers |a| <= 2 sqrt(q) (Hasse bound;
  Eisenstein vectors have eigenvalue 1 + q > 2 sqrt(q) and never occur).  A branch is closed
  when dim K equals e = sum of sigma_0(N/M) over its table classes.  At depth 1 (the full
  space) the root multiplicity m_a of a in charpoly(T_q) mod l is used first: m_a >=
  (algebraic multiplicity over Q) >= dim_Q ker(T_q - a), so m_a = e_a closes the branch.

  Proved when every branch closes (status ok): no rational newform of level N other than the
  f_E of the table classes of conductor N exists.  Reason: for an integer vector a, the
  rational joint eigenspace W_a of M^+ (+) Q has dim_Q W_a >= e_a + (number of rational
  newforms of level N with eigenvalues a that are not table newforms); its F_l-reduction has
  dim_{F_l} >= dim_Q (rank can only drop mod l); so dim_{F_l} = e_a leaves no room for an
  extra newform.  The newforms of distinct table classes of one conductor are checked to be
  distinct (some a_q differs, q <= 1000, q not dividing M); this check is part of the row.

  Fallback when msinit exceeds the stack: the same splitting on the newspace
  S_2^new(Gamma_0(N)) (mfinit([N,2],0), mfheckemat), where each newform of level N occurs
  exactly once (multiplicity one) and e counts only the table classes of conductor N.

  Not proved: status != ok rows (reported; they leave completeness at that level open).

Usage (from bsd-research/):
  python3 scripts/r2lb_complete.py WORKER NWORKERS [NMIN NMAX]
  -> data/r2lb/complete_<WORKER>of<NWORKERS>.csv   (levels N with N % NWORKERS == WORKER)
  Resumable: rows already present in the .part file are skipped; the file is renamed to its
  final name when the shard is complete.  Stack from STACK_MB (default 1900).
"""
import csv, os, sys, time
import cypari2
from cysignals.alarm import alarm, cancel_alarm, AlarmInterrupt

LEVEL_TIMEOUT = int(os.environ.get("LEVEL_TIMEOUT_S", 5400))  # per level and method

ALLBSD = "data/external/ecdata/allbsd.00000-09999"
FIELDS = ["N", "method", "msdim", "table_classes_N", "table_entries_divisors", "status", "primes_used",
          "leaves", "distinct_check", "seconds"]
L = 2**31 - 1

GP = r'''
cplsplit(N, Es, mults, l, usemf) = {
  my(M, d, qs = List(), Hs = List(), todo, nleaf = 0, q);
  if (usemf, M = mfinit([N, 2], 0); d = mfdim(M), M = msinit(N, 2, 1); d = msdim(M));
  todo = List([[matid(d) * Mod(1, l), vector(#Es, i, i), 0]]);
  while (#todo,
    my(b = todo[#todo]); listpop(todo);
    my(K = b[1], ids = b[2], dep = b[3], dimK = matsize(K)[2], e = 0);
    for (i = 1, #ids, e += mults[ids[i]]);
    if (dimK == e, nleaf++; next);
    if (dimK < e, return([d, "fail: dim below expected", #qs, nleaf]));
    dep++;
    if (dep > #qs,
      q = if (#qs, nextprime(qs[#qs] + 1), 2);
      while (N % q == 0, q = nextprime(q + 1));
      if (q > 1000, return([d, "fail: not isolated below 1000", #qs, nleaf]));
      listput(qs, q); listput(Hs, if (usemf, mfheckemat(M, q), mshecke(M, q)) * Mod(1, l)));
    my(qq = qs[dep], H = Hs[dep], B = sqrtint(4 * qq));
    if (dep == 1,
      \\ full space: one characteristic polynomial; the multiplicity m_a of the root a of
      \\ charpoly(T_q) mod l bounds dim_Q ker(T_q - a) from above
      my(chi = charpoly(H, 'x));
      for (a = -B, B,
        my(ida = [i | i <- ids, ellap(Es[i], qq) == a], ea = 0, ma = 0, c = chi);
        for (i = 1, #ida, ea += mults[ida[i]]);
        while (subst(c, 'x, a) == 0, c = c / ('x - a); ma++);
        if (ma == ea, nleaf += (ma > 0); next);
        if (ma < ea, return([d, "fail: multiplicity below expected", #qs, nleaf]));
        listput(todo, [K * matker((H - a) * K), ida, dep]));
      next);
    for (a = -B, B,
      my(Ka, ida);
      ida = [i | i <- ids, ellap(Es[i], qq) == a];
      Ka = K * matker((H - a) * K);
      if (matsize(Ka)[2] == 0 && #ida == 0, next);
      listput(todo, [Ka, ida, dep])));
  [d, "ok", #qs, nleaf]
}
'''
GP2 = r'''
distinctaq(N, Es) = {
  my(n = #Es);
  for (i = 1, n, for (j = i + 1, n,
    my(q = 2, same = 1);
    while (q <= 1000 && same, if (N % q, if (ellap(Es[i], q) != ellap(Es[j], q), same = 0)); q = nextprime(q + 1));
    if (same, return(0))));
  1
}
'''


def load_table():
    cls = {}
    for line in open(ALLBSD):
        f = line.split()
        N, c, num = int(f[0]), f[1], int(f[2])
        if num == 1:
            cls.setdefault(N, []).append((c, f[3]))
    return cls


def sigma0(n):
    return sum(1 for d in range(1, n + 1) if n % d == 0)


def main():
    w, k = int(sys.argv[1]), int(sys.argv[2])
    nmin = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    nmax = int(sys.argv[4]) if len(sys.argv) > 4 else 9999
    stack_mb = int(os.environ.get("STACK_MB", os.environ.get("PARI_STACK_MB", 1900)))
    p = cypari2.Pari()
    p.allocatemem(256 * 10**6, stack_mb * 10**6)
    p("default(nbthreads,1)")
    p(GP)
    p(GP2)
    assert bool(p(f"isprime({L})"))
    table = load_table()
    outdir = os.environ.get("R2LB_OUT", "data/r2lb")
    os.makedirs(outdir, exist_ok=True)
    final = f"{outdir}/complete_{w}of{k}.csv"
    part = final + ".part"
    done = set()
    if os.path.exists(part):
        done = {int(r["N"]) for r in csv.DictReader(open(part))}
    new = not os.path.exists(part)
    levels = [N for N in range(max(nmin, 1), nmax + 1) if N % k == w]
    with open(part, "a", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=FIELDS)
        if new:
            wr.writeheader()
        for N in levels:
            if N in done:
                continue
            t = time.time()
            Es, mults = [], []
            for M in range(1, N + 1):
                if N % M == 0 and M in table:
                    for c, a in table[M]:
                        Es.append(p.ellinit(p(a)))
                        mults.append(sigma0(N // M))
            nN = len(table.get(N, []))
            EN = [p.ellinit(p(a)) for c, a in table.get(N, [])]
            dist = int(p("distinctaq")(N, EN)) if nN > 1 else 1
            method = "ms"
            try:
                alarm(LEVEL_TIMEOUT)
                try:
                    res = p("cplsplit")(N, Es, mults, L, 0)
                finally:
                    cancel_alarm()
                d, st, nq, nl = int(res[0]), str(res[1]), int(res[2]), int(res[3])
            except (cypari2.PariError, AlarmInterrupt) as e:
                # fallback: the newspace S_2^new(Gamma_0(N)) itself (mfinit), where every
                # newform of level N occurs once and only the classes of conductor N count
                method = "mf"
                try:
                    alarm(LEVEL_TIMEOUT)
                    try:
                        res = p("cplsplit")(N, EN, [1] * nN, L, 1)
                    finally:
                        cancel_alarm()
                    d, st, nq, nl = int(res[0]), str(res[1]), int(res[2]), int(res[3])
                except (cypari2.PariError, AlarmInterrupt) as e2:
                    d, st, nq, nl = -1, ("error: " + (str(e).splitlines() or [type(e).__name__])[0][:60]
                                         + " | mf: " + (str(e2).splitlines() or [type(e2).__name__])[0][:60]), 0, 0
            if st == "ok" and not dist:
                st = "fail: two table classes not distinguished"
            wr.writerow({"N": N, "method": method, "msdim": d, "table_classes_N": nN,
                         "table_entries_divisors": len(Es), "status": st, "primes_used": nq,
                         "leaves": nl, "distinct_check": dist,
                         "seconds": f"{time.time() - t:.2f}"})
            fh.flush()
    rows = list(csv.DictReader(open(part)))
    if {int(r["N"]) for r in rows} >= set(levels):
        os.replace(part, final)
        print("shard complete", final, len(rows), "levels;",
              sum(r["status"] != "ok" for r in rows), "not ok")


if __name__ == "__main__":
    main()
