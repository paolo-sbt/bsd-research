#!/usr/bin/env python3
"""Plus modular symbol {0, oo} per isogeny class, completing scripts/modsym_classes.py.

Classes whose single-curve call msfromell(E,1) ran out of stack are handled here.

Rank-0 classes (need L(E,1) != 0), mode "rank0", one msinit per conductor:
  M = msinit(N, 2, 1) is the plus quotient of weight-2 modular symbols for Gamma_0(N).
  phi = row of mseval(M, e_j, [0, oo]) over the basis vectors e_j of M.
  Over F_l (l = 2^61 - 1, then nextprime(2^62) on retry) start with K = whole space and
  for primes q not dividing N set K <- K * ker((T_q mod l) - a_q(E)) * K, until K has
  one column; value = phi * K[,1] mod l.
  Proved: a value that is non-zero mod l shows that the rational plus symbol of the
  newform of E is non-zero, hence L(E,1) != 0 (Manin). Reason: the F_l-kernel can only be
  larger than the reduction of the rational eigenline, and when it is one-dimensional it
  equals that reduction; Eisenstein vectors do not occur because T_q acts on them by
  1+q > 2 sqrt(q) >= |a_q(E)|. Such rows are written as "nonzero mod <l>: <value>" with
  L1_vanishes_exactly = 0.
  Not proved: a value equal to 0 mod l says nothing (the symbol may vanish mod l by
  accident). Those curves are retried with the second prime; if still zero, or if no
  one-dimensional eigenspace is isolated, the row is an error row.

Rank-2 classes (need L(E,1) = 0 exactly), mode "rank2": the exact single-curve call
  msfromell(E,1), then mseval(M,x,[0,oo]), with a large stack; the exact rational is
  recorded (0 proves L(E,1) = 0). Failures are recorded as error rows.

Usage (repository root):
  python3 scripts/modsym_kernel.py rank0 WORKER NWORKERS [STACK_MB]  -> data/modsym/k_r0_WORKER.csv
  python3 scripts/modsym_kernel.py rank2 WORKER NWORKERS [STACK_MB]  -> data/modsym/k_r2_WORKER.csv
  STACK_MB=3500 python3 scripts/modsym_kernel.py validate N1 N2 ...   compare with existing exact rows
Resumable: rows already present in the output file (without error) are skipped.
"""
import csv, glob, os, sys, time
from collections import defaultdict
import cypari2

FIELDS = ["conductor", "class", "representative", "curves_in_class", "r_an", "root_number",
          "symbol_0_oo_plus", "L1_vanishes_exactly"]
GP = r'''
symsNp(N, Es, l) = {
  my(M = msinit(N, 2, 1), d = msdim(M), T = Map(), phi, res = vector(#Es));
  phi = vector(d, j, mseval(M, matid(d)[, j], [0, oo]));
  for (i = 1, #Es,
    res[i] = iferr(
      my(E = Es[i], K = matid(d) * Mod(1, l), q = 2, H);
      while (matsize(K)[2] > 1,
        if (N % q,
          if (!mapisdefined(T, q, &H), H = mshecke(M, q) * Mod(1, l); mapput(T, q, H));
          K = K * matker((H - ellap(E, q)) * K));
        q = nextprime(q + 1);
        if (q > 2000, error("eigenspace not isolated")));
      if (matsize(K)[2] < 1, error("empty eigenspace"));
      lift(phi * K[, 1]),
      e, Str("error: ", errname(e))));
  res
}
'''
L1, L2 = 2**61 - 1, 4611686018427388039      # 2^61-1 and nextprime(2^62)


def best_rows():
    best = {}
    for f in sorted(glob.glob("data/modsym/*.csv")):
        for r in csv.DictReader(open(f)):
            key = (int(r["conductor"]), r["class"])
            if key not in best or best[key]["symbol_0_oo_plus"].startswith("error"):
                best[key] = r
    return best


def main():
    mode = sys.argv[1]
    t0 = time.time()
    stack_mb = int(os.environ.get("STACK_MB", 1900))
    if mode != "validate":
        w, k = int(sys.argv[2]), int(sys.argv[3])
        if len(sys.argv) > 4:
            stack_mb = int(sys.argv[4])
    p = cypari2.Pari()
    p.allocatemem(256 * 10**6, stack_mb * 10**6)
    p('default(datadir,"data/external/data")')
    p("default(nbthreads,1)")
    p(GP)
    assert p(f"isprime({L1}) && isprime({L2}) && nextprime(2^62)=={L2}")
    ainvs = {r["label"]: r["ainvs"] for r in csv.DictReader(open("data/bsd_verification.csv"))}
    curve = lambda lab: p.ellinit(p(ainvs[lab]))

    def rank0_values(N, labs):
        """-> list of (string value, vanishes flag or None)"""
        vals = [str(v) for v in p("symsNp")(N, [curve(l) for l in labs], L1)]
        out = [None] * len(labs)
        retry = []
        for i, v in enumerate(vals):
            if v.startswith("error") or v == "0":
                retry.append(i)
            else:
                out[i] = f"nonzero mod 2^61-1: {v}"
        if retry:
            v2 = [str(v) for v in p("symsNp")(N, [curve(labs[i]) for i in retry], L2)]
            for i, v in zip(retry, v2):
                out[i] = ("error: zero or undecided modulo both primes" if v == "0" or v.startswith("error")
                          else f"nonzero mod {L2}: {v}")
        return out

    best = best_rows()
    if mode == "validate":
        bad = 0
        for N in map(int, sys.argv[2:]):
            ref = [r for (n, c), r in sorted(best.items())
                   if n == N and not r["symbol_0_oo_plus"].startswith("error")
                   and r["r_an"] in ("0", "2")]
            t = time.time()
            vals = rank0_values(N, [r["representative"] for r in ref]) if ref else []
            for r, v in zip(ref, vals):
                # exact zero must give zero mod l (reported as an error row), non-zero must stay non-zero
                same = (r["symbol_0_oo_plus"] != "0") == v.startswith("nonzero")
                bad += not same
                print(N, r["representative"], r["symbol_0_oo_plus"][:20], v[:40],
                      "ok" if same else "MISMATCH", flush=True)
            print(f"conductor {N}: {len(ref)} classes, {time.time() - t:.1f}s", flush=True)
        print("mismatches", bad)
        sys.exit(1 if bad else 0)

    rk = "0" if mode == "rank0" else "2"
    todo = defaultdict(list)
    for (N, c), r in sorted(best.items()):
        if r["symbol_0_oo_plus"].startswith("error") and r["r_an"] == rk:
            todo[N].append(r)
    conds = sorted(todo)[w::k]
    out = f"data/modsym/k_r{rk}_{w}.csv"
    done = set()
    if os.path.exists(out):
        done = {(int(r["conductor"]), r["class"]) for r in csv.DictReader(open(out))
                if not r["symbol_0_oo_plus"].startswith("error")}
    new = not os.path.exists(out)
    with open(out, "a", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=FIELDS)
        if new:
            wr.writeheader()
        for N in conds:
            rs = [r for r in todo[N] if (N, r["class"]) not in done]
            if not rs:
                continue
            if mode == "rank0":
                try:
                    vals = rank0_values(N, [r["representative"] for r in rs])
                except Exception as exc:
                    vals = [f"error: {str(exc)[:50]}"] * len(rs)
            else:
                vals = []
                for r in rs:
                    try:
                        vals.append(str(p('(E)->my(M,x);[M,x]=msfromell(E,1);mseval(M,x,[0,oo])')(
                            curve(r["representative"]))))
                    except Exception as exc:
                        vals.append(f"error: {str(exc)[:50]}")
            for r, v in zip(rs, vals):
                wr.writerow({**{f: r[f] for f in FIELDS[:6]}, "symbol_0_oo_plus": v,
                             "L1_vanishes_exactly": "" if v.startswith("error")
                             else int(v == "0")})
            fh.flush()
            print(N, len(rs), f"{time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
