#!/usr/bin/env python3
"""CM curves of conductor < 10^4: complete list, r_an <= 1 exclusions, and certified
coefficients of L_p(E_0,T) at every good ordinary prime 5 <= p < 50 of the remaining classes.

Mode `list` (-> data/cm_fin10k/curves.csv, classes.csv, list.json).
  Step 1. Every elliptic curve over Q with complex multiplication has j in the 13 values of
  padic_ub.CM_J.  All curves over Q with a given j are (silverman2009, Proposition III.1.4(b)
  and Proposition X.5.4):
      j = 0     : y^2 = x^3 + B,   B in Q^*/Q^*6  (B a sixth-power-free integer);
      j = 1728  : y^2 = x^3 + A x, A in Q^*/Q^*4  (A a fourth-power-free integer);
      otherwise : the quadratic twists E_j^(d) of one curve E_j = ellfromj(j), d squarefree.
  A CM curve has integral j, hence potentially good reduction at every prime (silverman2009,
  Proposition VII.5.5), so for l >= 5 the conductor exponent is 0 (good) or 2 (additive, tame;
  silverman1994, Chapter IV, Section 10).  Hence for N < 10^4 the primes
  l >= 5 at which the reduction is additive have product < 100.  For l >= 5:
      j = 0, l | B (1 <= v_l(B) <= 5): Delta = -432 B^2 has 0 < v_l(Delta) < 12 (model minimal
        at l) and c4 = 0, so the reduction is additive;
      j = 1728, l | A (1 <= v_l(A) <= 3): Delta = -64 A^3, 0 < v_l(Delta) < 12, l | c4 = -48 A:
        additive;
      other j, l | d, l not dividing N(E_j): E_j has good reduction at l and the twist by the
        quadratic character ramified at l is not good at l (rho_E tensor chi_d and rho_E both
        unramified at l would force chi_d unramified at l), and not multiplicative (j integral):
        additive.
  So the enumeration below, over B = s 2^a 3^b prod l^e_l (0 <= a, b <= 5, 1 <= e_l <= 5),
  A = s 2^a 3^b prod l^e_l (0 <= a, b <= 3, 1 <= e_l <= 3), d = s 2^a 3^b m k (a, b in {0,1},
  m | the product of the primes >= 5 dividing N(E_j), k squarefree prime to 6 N(E_j)), s = +-1
  and prod l < 100, k < 100, contains every CM curve of conductor < 10^4.  The conductor is
  computed exactly (ellglobalred, Tate's algorithm), and the global minimal model
  (ellminimalmodel) identifies the curve.
  Step 2. The curves found are compared with data/bsd_verification.csv (both inclusions), and
  grouped by the Cremona class of the table; every class is checked to be one Q-isogeny class
  (ellisomat/ellisisom, in zeven_low.run_class).  For each class, zeven_low.run_class gives an
  interval certificate of the root number and of r_an(E) <= 1 (Lambda(1) != 0 if w = +1,
  Lambda'(1) != 0 if w = -1).  Cross-check, not used: symbol_0_oo_plus of
  data/modsym_classes.csv and ellrootno.  A class without an exclusion certificate is kept.

Mode `bound CLASS` (-> data/cm_fin10k/bound_<CLASS>.csv), CLASS one of the kept classes.
  For every kept class, E_0 = a curve of the class with j of a maximal order (fundamental D),
  and every prime 5 <= p < 50, p not dividing N, p split in K = Q(sqrt D), a_p != 0 mod p:
  plus symbol msfromell(E_0, 1) (one curve per call), Mazur-Tate-Teitelbaum Riemann sums at
  level n = 2, 3, ... (GP code mtt_run of padic_ub.py, unchanged, with its checks), until some
  i <= imax (2 if w = +1, 3 if w = -1) has v_p(a_i(P_n)) < n - 1, which certifies
  a_i(L_p) != 0 (lemma in the header of padic_ub.py).  Level n is allowed while
  p^n <= MAX_EVAL.  For the good primes 5 <= p < 50 not split in K a row with checks_ok =
  nonsplit records a_p (cert = -1 iff a_p = 0 mod p, i.e. p is not ordinary).

Usage (from bsd-research/; one process, nbthreads 1, stack from STACK_MB or PARI_STACK_MB):
    python3 scripts/cm_fin10k.py list
    python3 scripts/cm_fin10k.py bound CLASS     (for each kept class)
    python3 scripts/cm_fin10k.py summary         -> data/cm_fin10k/summary.json
"""
import csv, json, os, sys, time
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import padic_ub as pu
import zeven_cert as zc
import zeven_low as zl

OUTDIR = "data/cm_fin10k"
NMAX = 9999
PRIMES_P = [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
MAX_EVAL = 120000


def squarefree_upto(bound, avoid):
    """Squarefree k < bound with all prime factors >= 5 and not in avoid; with factor lists."""
    out = []
    for k in range(1, bound):
        f, m, ok = [], k, True
        for l in range(2, k + 1):
            if m % l == 0:
                m //= l
                if m % l == 0 or l < 5 or l in avoid:
                    ok = False
                    break
                f.append(l)
            if m == 1:
                break
        if ok:
            out.append((k, f))
    return out


def exps(f, emax):
    """All prod l^e_l, 1 <= e_l <= emax, for l in f."""
    vals = [1]
    for l in f:
        vals = [v * l ** e for v in vals for e in range(1, emax + 1)]
    return vals


def candidates(pari):
    """Yield (j, parameter, ellinit curve) for the enumeration of Step 1."""
    ks = squarefree_upto(100, set())
    for s in (1, -1):
        for a in range(6):
            for b in range(6):
                for k, f in ks:
                    for m in exps(f, 5):
                        B = s * 2 ** a * 3 ** b * m
                        yield 0, f"B={B}", pari.ellinit([0, 0, 0, 0, B])
    for s in (1, -1):
        for a in range(4):
            for b in range(4):
                for k, f in ks:
                    for m in exps(f, 3):
                        A = s * 2 ** a * 3 ** b * m
                        yield 1728, f"A={A}", pari.ellinit([0, 0, 0, A, 0])
    for j in pu.CM_J:
        if j in (0, 1728):
            continue
        Ej = pari.ellinit(pari.ellfromj(j))
        Nj = int(pari.ellglobalred(Ej)[0])
        S = [int(l) for l in pari.factor(Nj)[0] if int(l) >= 5]
        subs = [1]
        for l in S:
            subs = subs + [v * l for v in subs]
        for s in (1, -1):
            for a in range(2):
                for b in range(2):
                    for msub in subs:
                        for k, f in squarefree_upto(100, set(S)):
                            d = s * 2 ** a * 3 ** b * msub * k
                            E = Ej if d == 1 else pari.ellinit(pari.elltwist(Ej, pari(f"x^2-({d})")))
                            yield j, f"d={d}", E


def ainv_str(pari, E):
    return "[" + ", ".join(str(int(pari("(E,i)->E[i]")(E, i))) for i in range(1, 6)) + "]"


def list_mode():
    t0 = time.time()
    os.makedirs(OUTDIR, exist_ok=True)
    pari = pu.make_pari()
    found = {}
    ncand = 0
    jbad = []
    for j, par, E in candidates(pari):
        ncand += 1
        N = int(pari.ellglobalred(E)[0])
        if N > NMAX:
            continue
        Em = pari.ellminimalmodel(E)
        jj = pari("(E)->E.j")(Em)
        if int(jj) != j:
            jbad.append(par)
        key = ainv_str(pari, Em)
        found.setdefault(key, (N, j, par))
    t_enum = time.time() - t0
    # table
    cls = pu.load_classes()
    lab_of = {}
    table_cm = set()
    for (N, c), rs in cls.items():
        if N > NMAX:
            continue
        for r in rs:
            key = r["ainvs"].replace(" ", "").replace(",", ", ")
            lab_of[key] = (N, c, r["label"])
            E = pari.ellinit([int(x) for x in r["ainvs"].strip("[]").split(",")])
            jj = pari("(E)->E.j")(E)
            if jj.type() == "t_INT" and int(jj) in pu.CM_J:
                table_cm.add(key)
    missing_in_table = sorted(k for k in found if k not in lab_of)
    missing_in_enum = sorted(k for k in table_cm if k not in found)
    cm_classes = sorted({lab_of[k][:2] for k in found if k in lab_of})
    tmp = f"{OUTDIR}/curves.csv.part"
    with open(tmp, "w", newline="") as fh:
        wr = csv.writer(fh)
        wr.writerow(["label", "conductor", "class", "j", "cm_disc", "parameter", "ainvs"])
        for k in sorted(found, key=lambda k: (found[k][0], lab_of.get(k, ("", "", ""))[2])):
            N, j, par = found[k]
            lab = lab_of.get(k, (N, "", ""))
            wr.writerow([lab[2], N, lab[1], j, pu.CM_J[j], par, k])
    os.replace(tmp, f"{OUTDIR}/curves.csv")
    # classes: isogeny check, root number and r_an <= 1 certificates
    ms = {(int(r["conductor"]), r["class"]): r for r in csv.DictReader(open(pu.MODSYM))}
    cert = zc.Cert()
    rows = []
    for (N, c) in cm_classes:
        crows = cls[(N, c)]
        out = zl.run_class(pari, cert, f"{N}{c}", crows)
        js = []
        for r in crows:
            E = pari.ellinit([int(x) for x in r["ainvs"].strip("[]").split(",")])
            js.append(int(pari("(E)->E.j")(E)))
        out["j_list"] = " ".join(str(j) for j in js)
        out["maximal_order_curve"] = int(any(pu.CM_J.get(j) in pu.FUNDAMENTAL for j in js))
        out["all_cm"] = int(all(j in pu.CM_J for j in js))
        m = ms.get((N, c))
        out["modsym_0_oo_plus"] = m["symbol_0_oo_plus"] if m else ""
        out["kept"] = int(out["ran_cert"] != 1)
        rows.append(out)
    fields = zl.FIELDS + ["j_list", "maximal_order_curve", "all_cm", "modsym_0_oo_plus", "kept"]
    tmp = f"{OUTDIR}/classes.csv.part"
    with open(tmp, "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=fields)
        wr.writeheader()
        for r in rows:
            wr.writerow(r)
    os.replace(tmp, f"{OUTDIR}/classes.csv")
    # modsym cross-check: w = +1 certified rows must have a non-zero symbol
    ms_disagree = [r["cls"] for r in rows if r["ran_cert"] == 1 and r["mode"] == "w+" and r["modsym_0_oo_plus"] in ("0", "")]
    ms_zero_kept = [r["cls"] for r in rows if r["kept"] and r["modsym_0_oo_plus"] != "0"]
    res = {
        "candidates": ncand,
        "curves_found": len(found),
        "j_mismatch": jbad,
        "table_cm_curves": len(table_cm),
        "found_not_in_table": missing_in_table,
        "table_not_found": missing_in_enum,
        "cm_classes": len(cm_classes),
        "classes_isog_ok": sum(1 for r in rows if r["isog_ok"] == 1),
        "classes_all_cm": sum(1 for r in rows if r["all_cm"] == 1),
        "classes_with_maximal_order_curve": sum(1 for r in rows if r["maximal_order_curve"] == 1),
        "mode_counts": {m: sum(1 for r in rows if r["mode"] == m) for m in ("w+", "w-", "none")},
        "w_pari_disagrees": [r["cls"] for r in rows if (r["mode"] == "w+" and r["w_pari"] != 1)
                             or (r["mode"] == "w-" and r["w_pari"] != -1)],
        "excluded": sum(1 for r in rows if r["ran_cert"] == 1),
        "kept": [r["cls"] for r in rows if r["kept"]],
        "kept_modes": {r["cls"]: r["mode"] for r in rows if r["kept"]},
        "modsym_disagrees_with_w+_cert": ms_disagree,
        "kept_with_nonzero_modsym": ms_zero_kept,
        "seconds_enumeration": round(t_enum, 2),
        "seconds_total": round(time.time() - t0, 2),
    }
    tmp = f"{OUTDIR}/list.json.part"
    json.dump(res, open(tmp, "w"), indent=1)
    os.replace(tmp, f"{OUTDIR}/list.json")
    print(json.dumps(res, indent=1), flush=True)


FIELDS_B = ["class", "label0", "conductor", "cm_disc", "w", "imax", "p", "kronecker", "ap",
            "n", "prec", "i", "coef_mod", "v_coef", "coefs_mod", "scale_vp", "checks_ok", "cert",
            "seconds"]


def bound_mode(only):
    t0 = time.time()
    lst = json.load(open(f"{OUTDIR}/list.json"))
    assert only in lst["kept"]
    crow = {r["cls"]: r for r in csv.DictReader(open(f"{OUTDIR}/classes.csv"))}
    cls = pu.load_classes()
    pari = pu.make_pari()
    out = []
    for name in [only]:
        N = int(crow[name]["conductor"])
        c = name[len(str(N)):]
        pick = None
        for r in cls[(N, c)]:
            E = pari.ellinit([int(x) for x in r["ainvs"].strip("[]").split(",")])
            j = pari("(E)->E.j")(E)
            if j.type() == "t_INT" and pu.CM_J.get(int(j)) in pu.FUNDAMENTAL:
                pick = (r["label"], E, pu.CM_J[int(j)])
                break
        lab, E0, D = pick
        assert int(pari.ellglobalred(E0)[0]) == N
        w = int(pari.ellrootno(E0))
        imax = 2 if w == 1 else 3
        Mx = pari.msfromell(E0, 1)
        M, x = Mx[0], Mx[1]
        for p in PRIMES_P:
            kr = int(pari.kronecker(D, p))
            if N % p == 0:
                continue
            if kr != 1:
                # good reduction, p not split in K: record a_p (not ordinary iff a_p = 0 mod p)
                ap = int(pari.ellap(E0, p))
                out.append({"class": name, "label0": lab, "conductor": N, "cm_disc": D, "w": w,
                            "imax": imax, "p": p, "kronecker": kr, "ap": ap,
                            "checks_ok": "nonsplit", "cert": -1 if ap % p == 0 else -2})
                continue
            t1 = time.time()
            ap = int(pari.ellap(E0, p))
            row = {"class": name, "label0": lab, "conductor": N, "cm_disc": D, "w": w,
                   "imax": imax, "p": p, "kronecker": kr, "ap": ap, "cert": 0}
            if ap % p == 0:
                row["checks_ok"] = "ap=0 mod p"
                out.append(row)
                continue
            S = pari.mseval(M, x)
            scale = -min(int(pari.valuation(s, p)) for s in S if s != 0)
            xs = x * pari(p) ** scale
            row["scale_vp"] = scale
            n = 2
            while p ** n <= MAX_EVAL and not row["cert"]:
                ok, coef, al = pari("mtt_run")(M, xs, p, n, imax, ap)
                coef = [int(t) for t in coef]
                row.update({"n": n, "checks_ok": int(ok),
                            "coefs_mod": " ".join(str(t % p ** (n - 1)) for t in coef)})
                if int(ok) != 1:
                    break
                for i in range(imax + 1):
                    v = pu.vp(coef[i], p)
                    if v < n - 1:
                        row.update({"prec": f"{p}^{n - 1}", "i": i, "coef_mod": coef[i] % p ** (n - 1),
                                    "v_coef": v, "cert": 1})
                        break
                n += 1
            row["seconds"] = f"{time.time() - t1:.2f}"
            out.append(row)
            print(row, flush=True)
    tmp = f"{OUTDIR}/bound_{only}.csv.part"
    with open(tmp, "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=FIELDS_B)
        wr.writeheader()
        for r in out:
            wr.writerow(r)
    os.replace(tmp, f"{OUTDIR}/bound_{only}.csv")
    sp = [r for r in out if r["checks_ok"] != "nonsplit"]
    print(json.dumps({"pairs": len(sp), "certified": sum(r["cert"] for r in sp),
                      "max_i": max(int(r.get("i", 9)) for r in sp if r["cert"]),
                      "seconds": round(time.time() - t0, 2)}), flush=True)


def summary_mode():
    lst = json.load(open(f"{OUTDIR}/list.json"))
    res = {"kept": lst["kept"], "pairs": [], "uncertified": [], "missing_class_files": [],
           "nonsplit_good": [], "nonsplit_ordinary": []}
    for name in lst["kept"]:
        f = f"{OUTDIR}/bound_{name}.csv"
        if not os.path.exists(f):
            res["missing_class_files"].append(name)
            continue
        for r in csv.DictReader(open(f)):
            if r["checks_ok"] == "nonsplit":
                res["nonsplit_good"].append(f"{name}:p={r['p']}:ap={r['ap']}")
                if r["cert"] != "-1":
                    res["nonsplit_ordinary"].append(f"{name}:p={r['p']}")
                continue
            res["pairs"].append(f"{name}:p={r['p']}:i={r['i']}:n={r['n']}:cert={r['cert']}")
            if r["cert"] != "1" or r["checks_ok"] != "1" or int(r["i"]) > int(r["imax"]):
                res["uncertified"].append(f"{name}:p={r['p']}")
    res["n_pairs"] = len(res["pairs"])
    res["all_certified"] = (not res["uncertified"] and not res["missing_class_files"]
                            and not res["nonsplit_ordinary"])
    tmp = f"{OUTDIR}/summary.json.part"
    json.dump(res, open(tmp, "w"), indent=1)
    os.replace(tmp, f"{OUTDIR}/summary.json")
    print(json.dumps(res, indent=1), flush=True)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["list"]:
        list_mode()
    elif len(a) == 2 and a[0] == "bound":
        bound_mode(a[1])
    elif a == ["summary"]:
        summary_mode()
    else:
        print(__doc__)
        sys.exit(2)
