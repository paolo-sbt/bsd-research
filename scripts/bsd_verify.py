#!/usr/bin/env python3
"""Numerical verification of the Birch and Swinnerton-Dyer formula over Cremona's tables.

For every elliptic curve E/Q in the Cremona database (as packaged for PARI/GP, see
scripts/fetch_data.sh) with conductor in [NMIN, NMAX], compute

  r_an      analytic rank (order of vanishing of L(E,s) at s=1, numerically)
  L*        leading Taylor coefficient L^(r)(E,1)/r!
  r_lo,r_hi 2-descent bounds on the Mordell-Weil rank (PARI ellrank)
  ngens     number of database generators, checked to lie on E and to be independent
  Reg       regulator of the database generators (Neron-Tate height pairing,
            PARI normalisation, which matches the BSD normalisation)
  sat_ok    generators are p-saturated for all p <= SAT_BOUND (PARI ellsaturation)
  Omega     real period times the number of connected components of E(R)
  tam       product of the local Tamagawa numbers c_p over finite p
  tors      order of the torsion subgroup
  sha_an    L* * tors^2 / (Omega * Reg * tam)

and, for a cross-check, sha_an from PARI's ellbsd() constant. Each curve is computed
at two working precisions; the column prec_agree records the agreement in digits.

All quantities are floating point: the output is NUMERICALLY-VERIFIED evidence, not a
proof. See paper/main.tex, Section 5, for what is and is not rigorous.

Usage: python3 scripts/bsd_verify.py NMIN NMAX OUT.csv
Runs serially; scripts/run_sweep.sh runs conductor chunks in parallel processes.
Each curve has a time limit (CURVE_TIMEOUT seconds); a curve that exceeds it is
recorded with status "timeout", never dropped. Run from the repository root.
"""
import csv
import math
import sys

DATADIR = "data/external/data"
SAT_BOUND = 100
PREC_LO, PREC_HI = 38, 57          # decimal digits
CURVE_TIMEOUT = 120                 # seconds
FIELDS = ["label", "ainvs", "conductor", "root_number", "r_an", "lstar", "r_lo", "r_hi",
          "ngens", "gens_on_curve", "regulator", "sat_ok", "omega", "tamagawa_prod",
          "torsion", "sha_an", "sha_round", "sha_err", "sha_is_square", "sha_an_ellbsd",
          "prec_agree_digits", "rank_consistent", "rank_proof", "status"]

_pari = None


def pari():
    global _pari
    if _pari is None:
        import cypari2
        _pari = cypari2.Pari()
        _pari.allocatemem(192 * 10**6)
        _pari(f'default(datadir,"{DATADIR}")')
    return _pari


def compute(p, ainvs, gens, digits):
    p.set_real_precision(digits)
    E = p.ellinit(ainvs)
    r_an, lval = p.ellanalyticrank(E)
    r_an = int(r_an)
    lstar = lval / math.factorial(r_an)
    gr = p.ellglobalred(E)
    tam = int(gr[2])
    tors = int(p.elltors(E)[0])
    disc = E.disc()
    ncomp = 2 if p.sign(disc) > 0 else 1
    omega = E.omega()[0] * ncomp
    if len(gens) == 0:
        reg = p(1)
    else:
        reg = p.matdet(p.ellheightmatrix(E, gens))
    sha = lstar * tors**2 / (omega * reg * tam)
    bsdc = p.ellbsd(E)                      # Omega * prod c_p / tors^2 (PARI convention)
    sha2 = lstar / (bsdc * reg)
    return E, r_an, lstar, reg, omega, tam, tors, sha, sha2


def verify(item):
    label, ainvs, gens = item
    p = pari()
    from cysignals.alarm import alarm, cancel_alarm, AlarmInterrupt
    from cysignals.signals import SignalError   # a PARI crash (e.g. in ellrank) is recorded, not fatal
    try:
        alarm(CURVE_TIMEOUT)
        E, r_an, lstar, reg, omega, tam, tors, sha, sha2 = compute(p, ainvs, gens, PREC_HI)
        _, r_an2, lstar2, _, _, _, _, shab, _ = compute(p, ainvs, gens, PREC_LO)
        p.set_real_precision(PREC_HI)
        on = all(bool(p.ellisoncurve(E, g)) for g in gens)
        rk = p.ellrank(E)
        r_lo, r_hi = int(rk[0]), int(rk[1])
        r_lo = max(r_lo, len(gens) if (on and (len(gens) == 0 or abs(float(reg)) > 1e-20)) else 0)
        if gens:
            sat = p.ellsaturation(E, gens, SAT_BOUND)
            sat_ok = bool(abs(float(p.matdet(p.ellheightmatrix(E, sat))) - float(reg)) < 1e-12 * max(1.0, float(reg)))
        else:
            sat_ok = True
        sha_f = float(sha)
        sha_round = int(p.round(sha))
        err_g = p.abs(sha - sha_round)                       # computed at PREC_HI digits
        err = float(err_g)
        is_sq = sha_round > 0 and math.isqrt(sha_round) ** 2 == sha_round
        diff = p.abs(sha - shab)                             # PREC_HI vs PREC_LO run
        agree = PREC_LO if diff == 0 else max(0, int(-float(p.log(diff / p.max(1, p.abs(sha))) / p.log(10))))
        bsd_diff = float(p.abs(sha2 - sha) / p.max(1, p.abs(sha)))
        rank_ok = (r_lo <= r_an <= r_hi) and r_an == len(gens)
        # How rank E(Q) = r_an is justified:
        #   descent: 2-descent upper bound equals the number of independent generators;
        #   GZK:     r_an <= 1, so rank = r_an by Gross-Zagier and Kolyvagin (KNOWN-THEOREM),
        #            given that the analytic rank itself is determined correctly;
        #   open:    neither applies.
        rank_proof = "descent" if (r_lo == r_hi == r_an) else ("GZK" if r_an <= 1 else "open")
        ok = (rank_ok and r_an == r_an2 and err < 1e-20 and is_sq and on and sat_ok
              and bsd_diff < 1e-20 and agree >= 30 and rank_proof != "open")
        cancel_alarm()
        status = "ok" if ok else "check"
        return {"label": label, "ainvs": str(list(ainvs)), "conductor": int(p.ellglobalred(E)[0]),
                "root_number": int(p.ellrootno(E)), "r_an": r_an, "lstar": f"{float(lstar):.18e}",
                "r_lo": r_lo, "r_hi": r_hi, "ngens": len(gens), "gens_on_curve": int(on),
                "regulator": f"{float(reg):.18e}", "sat_ok": int(sat_ok),
                "omega": f"{float(omega):.18e}", "tamagawa_prod": tam, "torsion": tors,
                "sha_an": f"{sha_f:.18e}", "sha_round": sha_round, "sha_err": "0" if err_g == 0 else f"{err:.2e}",
                "sha_is_square": int(is_sq), "sha_an_ellbsd": f"{float(sha2):.18e}",
                "prec_agree_digits": agree, "rank_consistent": int(rank_ok), "rank_proof": rank_proof, "status": status}
    except AlarmInterrupt:
        return {"label": label, "ainvs": str(list(ainvs)), "status": "timeout"}
    except (Exception, SignalError) as exc:  # recorded, never silently dropped
        cancel_alarm()
        return {"label": label, "ainvs": str(list(ainvs)), "status": f"error: {type(exc).__name__}: {str(exc)[:120]}"}


def curves(nmin, nmax):
    p = pari()
    for n in range(nmin, nmax + 1):
        try:
            rows = p.ellsearch(n)
        except Exception:
            continue
        for row in rows:
            yield (str(row[0]), [int(a) for a in row[1]], [[str(c) for c in g] for g in row[2]])


def main():
    nmin, nmax, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    n_ok = n_bad = n = 0
    with open(out + ".part", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS, restval="")
        w.writeheader()
        for item in curves(nmin, nmax):
            res = verify(item)
            w.writerow(res)
            n += 1
            if res["status"] == "ok":
                n_ok += 1
            else:
                n_bad += 1
                print("CHECK", res["label"], res["status"], file=sys.stderr, flush=True)
    import os
    os.replace(out + ".part", out)
    print(f"[{nmin},{nmax}] curves={n} ok={n_ok} check={n_bad}")


if __name__ == "__main__":
    main()
