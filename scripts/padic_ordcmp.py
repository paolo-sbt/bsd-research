#!/usr/bin/env python3
"""Certified bound ord_{T=0} L_p(E,T) <= r_an(E) for every non-CM isogeny class of conductor
N < 10^4 with r_an >= 2 and EVERY odd prime p <= 31 of good ordinary reduction.

This extends scripts/padic_ub.py (whose routines make_pari, the GP function mtt_run, vp,
load_classes, shard_of and the CM table are imported unchanged).  Differences from padic_ub.py:
  1. all odd primes p <= 31 are treated (padic_ub.py stops at the first prime that succeeds);
  2. p = 3 is included, with the error exponent e below;
  3. there is no surjectivity filter: a prime p where E[p] is reducible is closed by an exact
     reducibility certificate instead (the statement is vacuous there), and at the other primes
     the bound is proved for every curve of the class without any image hypothesis.

Per class (non-CM; CM classes get one row with status `cm` and are out of scope):
  E_0 = the first curve of the class (Cremona numbering), w = ellrootno(E_0),
  imax = 2 if w = +1, imax = 3 if w = -1; one msfromell(E_0,1) call (K1).
Per odd prime p <= 31, one row:
  status `bad`  : p | N (outside the statement);
  status `ss`   : a_p == 0 mod p (supersingular, outside the statement);
  status `red`  : E_0[p] reducible, certified exactly (see below);
  status `bound`: an index i <= imax with the T^i coefficient of L_p(E_0,T) certified non-zero;
  status `fail` : neither (reported by label and p in the summary).

Bound certificate.  P_n(T) is the level-n Riemann sum of mtt_run (see padic_ub.py for the
measure, its integrality after rescaling phi and the consistency checks).  For t in Z_p and
k >= 1, binom(p^{n-1} t, k) = (p^{n-1} t / k) binom(p^{n-1} t - 1, k - 1), so
v_p(binom(p^{n-1} t, k)) >= n - 1 - v_p(k).  Hence
    a_i(L_p) == a_i(P_n)  mod p^{n-1-e(i)},   e(i) = max_{1 <= k <= i} v_p(k)
(e(0) = 0).  For i <= 3 this is e = 0 when p >= 5, and for p = 3: e = 0 if i <= 2, e = 1 if
i = 3.  mtt_run returns a_i(P_n) mod p^n, so v_p(a_i(P_n)) < n - 1 - e(i) is read off exactly
and certifies a_i(L_p) != 0.  The checks of mtt_run (T_p-eigen relation between levels n and
n-1 on all residues, and a_0(P_n) = (1 - 1/alpha)^2 phi(0) mod p^n) must pass at every level
used.  Levels n = 3, 4, ... with p^n <= MAX_EVAL (40000, as in padic_ub.py); if no level
certifies and E_0[p] is irreducible, further levels with p^n <= EVAL_HI (default 10^6,
environment ORDCMP_EVAL_HI).

Reducibility certificate (exact, independent of ellisomat).  ellisomat(E_0, p) proposes the
curves p-power isogenous to E_0; for a curve at isogeny degree exactly p it gives the kernel
polynomial g in the x-coordinate of the model of E_0.  The certificate checks, in Q[x]:
  deg g = (p-1)/2, g squarefree, g divides elldivpol(E_0, p) (roots = x(P), P of order p),
  and for k = 2..(p-1)/2, with ellxn(E_0,k) = [A_k, B_k] (x([k]P) = A_k(x)/B_k(x)):
  gcd(g, B_k) = 1 and g divides B_k^d g(A_k/B_k) (d = deg g).
Then for a root x(P) of g the (p-1)/2 distinct values x([k]P), 1 <= k <= (p-1)/2, are all roots
of g, so x(<P> - 0) = roots(g); this set is Galois stable, so <P> is a Q-rational subgroup of
order p and E_0[p] is reducible.

Cross-check (not part of the certificate): PARI mspadicseries (mspadicinit(M,p,XPREC,0)) on
the same plus symbol, against a_0..a_3 of the Riemann sum at the top level p^n <= MAX_EVAL; the
valuations and the ratios a_i/a_j of the determined coefficients must agree at the precision of
both (field xcheck: 1 agree, 0 disagree, empty = not run).  Run for the rows with status `bound`,
N <= 1000 and p in {3, 5, 7} when ORDCMP_XCHECK=1 (mspadicinit overflows a 2 GB stack at
N ~ 10^4).

Usage (from bsd-research/; one process, nbthreads 1, stack from STACK_MB or PARI_STACK_MB):
    python3 scripts/padic_ordcmp.py bound W K   -> data/padic_ordcmp/bound_<W>of<K>.csv
        (classes with crc32(str(N)) % K == W and numerical r_an >= 2, plus the classes of
         data/padic_ordcmp/extra.csv; .part until complete; resumable)
    python3 scripts/padic_ordcmp.py final       -> needs data/padic_ub/exclude_*of4.csv,
        data/padic_ub/complete.json (request R17) and data/zeven/low_0of1.csv (request R15):
        finds the classes with no r_an <= 1 certificate and no bound rows, runs `bound` on them
        (data/padic_ordcmp/bound_extra.csv), then writes summary.json and unproven.csv
    python3 scripts/padic_ordcmp.py --labels C1,C2   (direct test, prints rows, writes nothing)
"""
import csv, glob, json, os, sys, time
from collections import defaultdict

import cypari2

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from padic_ub import (make_pari, vp, load_classes, shard_of, CM_J, NMAX, MAX_EVAL)

OUTDIR = "data/padic_ordcmp"
EXTRA = f"{OUTDIR}/extra.csv"
UB_EXCLUDE = "data/padic_ub/exclude_*of4.csv"
UB_BOUND = "data/padic_ub/bound_*of4.csv"
UB_COMPLETE = "data/padic_ub/complete.json"
ZEVEN_LOW = "data/zeven/low_0of1.csv"
ZEVEN_CERT = "data/zeven/cert_0of1.csv"
PRIMES = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
EVAL_HI = int(os.environ.get("ORDCMP_EVAL_HI", str(10 ** 6)))
XCHECK = os.environ.get("ORDCMP_XCHECK", "0") == "1"
XPREC = {3: 6, 5: 5, 7: 4}          # mspadicinit precision for the cross-check
X_NMAX, X_PRIMES = 1000, (3, 5, 7)  # scope of the cross-check mode

GP_RED = r"""
ordcmp_redcert(E,p,g)={
  my(d=poldegree(g),h,A,B,H);
  if(d!=(p-1)/2,return(0));
  if(poldegree(gcd(g,g'))>0,return(0));
  if(elldivpol(E,p)%g!=0,return(0));
  for(k=2,(p-1)/2,
    [A,B]=ellxn(E,k);
    if(poldegree(gcd(g,B))>0,return(0));
    H=sum(j=0,d,polcoef(g,j)*A^j*B^(d-j));
    if(H%g!=0,return(0)));
  1;
}
"""

FIELDS = ["conductor", "class", "label0", "w", "imax", "msdim", "p", "ap", "status", "n",
          "prec_exp", "i", "e", "v_coef", "coef_mod", "scale_vp", "checks_ok", "levels",
          "kernel_poly", "red_ok", "xcheck", "xcheck_note", "seconds", "note"]


def setup(pari):
    pari("".join(line.strip() for line in GP_RED.strip().splitlines()))
    pari('ordcmp_kers(E,p)=my(r=ellisomat(E,p),L=r[1],D=r[2]);'
         '[L[i][2][3]|i<-[1..#L],D[1,i]==p];')
    pari('ordcmp_xs(M,xs,p,n)=my(Mp=mspadicinit(M,p,n,0),mu=mspadicmoments(Mp,xs),'
         'S=mspadicseries(mu));[[polcoef(S,i)|i<-[0..min(3,serprec(S,variable(S))-1)]]];')


def e_of(i, p):
    return max([0] + [vp(k, p) for k in range(1, i + 1)])


def red_cert(pari, E, p):
    """Return (kernel polynomial string, 1) if E[p] reducible is certified, else (kers, 0)."""
    kers = pari("ordcmp_kers")(E, p)
    for g in kers:
        if int(pari("ordcmp_redcert")(E, p, g)) == 1:
            return str(g), 1
    return ";".join(str(g) for g in kers), 0


def padic_split(z, p):
    """t_PADIC -> (valuation or None if z = O(p^k), absolute precision k, unit residue)."""
    if z.type() != "t_PADIC":
        return None
    prec = int(pari_glob.padicprec(z, p))
    if int(pari_glob("(z)->z==0")(z)):
        return (None, prec, 0)
    v = int(pari_glob.valuation(z, p))
    u = int(pari_glob("(z,p)->lift(z/p^valuation(z,p))")(z, p))
    return (v, prec, u)


pari_glob = None


def xcheck(pari, M, xs, p, ap):
    """Compare a_0..a_3 of the Riemann sums at the top level n (p^n <= MAX_EVAL; a_i known
    mod p^(n-1-e(i))) with mspadicseries: valuations, and ratios of determined coefficients."""
    imax = 3
    n = 3
    while p ** (n + 1) <= MAX_EVAL:
        n += 1
    ok, coef, al = pari("mtt_run")(M, xs, p, n, imax, ap)
    if int(ok) != 1:
        return 0, f"check failed n={n}"
    coef = [int(t) for t in coef]
    m = XPREC[p]
    S = pari("ordcmp_xs")(M, xs, p, m)[0]
    ours, theirs = [], []
    for i in range(imax + 1):
        pr = n - 1 - e_of(i, p)
        c = coef[i] % p ** pr
        ours.append((vp(c, p) if c else None, pr, c))
        theirs.append(padic_split(S[i], p) if i < len(S) else None)
    notes = []
    det = []
    for i in range(imax + 1):
        vo, po, co = ours[i]
        t = theirs[i]
        if t is None:
            notes.append(f"i{i}:nopadic")
            continue
        vt, pt, ut = t
        # valuations must agree whenever one side is determined below the other's precision
        if vo is not None and vt is not None and vo != vt:
            return 0, f"i{i}:v{vo}!={vt}"
        if vo is not None and vt is None and vo < pt:
            return 0, f"i{i}:ours v{vo}, theirs 0 mod p^{pt}"
        if vt is not None and vo is None and vt < po:
            return 0, f"i{i}:theirs v{vt}, ours 0 mod p^{po}"
        if vo is not None and vt is not None:
            det.append((i, vo, (co // p ** vo) % p ** (po - vo), po - vo, ut, pt - vt))
    # ratios of determined coefficients
    if len(det) >= 2:
        i0, v0, u0, r0, t0, s0 = det[0]
        for (i1, v1, u1, r1, t1, s1) in det[1:]:
            k = min(r0, r1, s0, s1)
            if k <= 0:
                continue
            q = p ** k
            if (u1 * t0 - t1 * u0) % q:
                return 0, f"ratio a{i1}/a{i0} differs mod p^{k}"
            notes.append(f"a{i1}/a{i0} ok mod p^{k}")
    notes.append(f"n={n} m={m} det={[d[0] for d in det]}")
    return 1, " ".join(notes)


def bound_class(pari, N, c, rows):
    t0 = time.time()
    base = {"conductor": N, "class": c}
    curves = []
    for r in rows:
        curves.append((r["label"], pari.ellinit([int(x) for x in r["ainvs"].strip("[]").split(",")])))
    E0lab, E0 = curves[0]
    j0 = pari("(E)->E.j")(E0)
    if j0.type() == "t_INT" and int(j0) in CM_J:
        return [dict(base, label0=E0lab, status="cm", p=0, note=f"CM D={CM_J[int(j0)]}",
                     seconds=f"{time.time() - t0:.2f}")]
    assert int(pari.ellglobalred(E0)[0]) == N
    w = int(pari.ellrootno(E0))
    imax = 2 if w == 1 else 3
    tab_w = rows[0]["root_number"]
    Mx = pari.msfromell(E0, 1)
    M, x = Mx[0], Mx[1]
    msdim = int(pari.msdim(M))
    S = pari.mseval(M, x)
    out = []
    for p in PRIMES:
        tp = time.time()
        row = dict(base, label0=E0lab, w=w, imax=imax, msdim=msdim, p=p, note="")
        if tab_w != str(w):
            row["note"] = f"table root_number {tab_w}"
        if N % p == 0:
            row["status"] = "bad"
            out.append(row)
            continue
        ap = int(pari.ellap(E0, p))
        row["ap"] = ap
        if ap % p == 0:
            row["status"] = "ss"
            out.append(row)
            continue
        levels = []
        try:
            g, red = red_cert(pari, E0, p)
            row["kernel_poly"] = g
            row["red_ok"] = red
            if red:
                row["status"] = "red"
                row["seconds"] = f"{time.time() - tp:.2f}"
                out.append(row)
                continue
            scale = -min(int(pari.valuation(s, p)) for s in S if s != 0)
            xs = x * pari(p) ** scale
            row["scale_vp"] = scale
            row["status"] = "fail"
            n = 3
            found = False
            while p ** n <= max(MAX_EVAL, EVAL_HI):
                ok, coef, al = pari("mtt_run")(M, xs, p, n, imax, ap)
                coef = [int(t) for t in coef]
                levels.append(n)
                if int(ok) != 1:
                    row["checks_ok"] = 0
                    row["note"] = (row["note"] + f" check failed n={n}").strip()
                    break
                row["checks_ok"] = 1
                for i in range(imax + 1):
                    e = e_of(i, p)
                    v = vp(coef[i], p)
                    if v < n - 1 - e:
                        row.update({"status": "bound", "n": n, "prec_exp": n - 1 - e, "i": i,
                                    "e": e, "v_coef": v, "coef_mod": coef[i] % p ** (n - 1 - e)})
                        found = True
                        break
                if found:
                    if XCHECK and N <= X_NMAX and p in X_PRIMES:
                        try:
                            xc, xn = xcheck(pari, M, xs, p, ap)
                        except cypari2.PariError as ex:
                            xc, xn = "", f"error: {str(ex)[:60]}"
                        row["xcheck"], row["xcheck_note"] = xc, xn
                    break
                n += 1
            if levels and p ** levels[-1] > MAX_EVAL:
                row["note"] = (row["note"] + " levels beyond MAX_EVAL used").strip()
        except cypari2.PariError as ex:
            row["status"] = "error"
            row["note"] = (row["note"] + f" error: {str(ex)[:80]}").strip()
        row["levels"] = " ".join(map(str, levels))
        row["seconds"] = f"{time.time() - tp:.2f}"
        out.append(row)
    out[0]["note"] = (out[0].get("note", "") + f" class {time.time() - t0:.2f}s").strip()
    return out


def keys_bound(cls, extra_file=EXTRA):
    keys = set()
    for k, rs in cls.items():
        if k[0] <= NMAX and max(int(r["r_an"]) for r in rs) >= 2:
            keys.add(k)
    if os.path.exists(extra_file):
        keys |= {(int(r["conductor"]), r["class"]) for r in csv.DictReader(open(extra_file))}
    return keys


def run_keys(pari, cls, keys, final, label):
    part = final + ".part"
    done = set()
    if os.path.exists(part):
        for r in csv.DictReader(open(part)):
            done.add((int(r["conductor"]), r["class"]))
    keys = sorted(keys)
    todo = [k for k in keys if k not in done]
    print(f"{label}: {len(keys)} classes, {len(todo)} to do", flush=True)
    new = not os.path.exists(part)
    fh = open(part, "a", newline="")
    wr = csv.DictWriter(fh, fieldnames=FIELDS)
    if new:
        wr.writeheader()
    for idx, k in enumerate(todo):
        N, c = k
        try:
            rows = bound_class(pari, N, c, cls[k])
        except cypari2.PariError as ex:
            rows = [{"conductor": N, "class": c, "status": "error", "p": 0,
                     "note": f"error: {str(ex)[:80]}"}]
        for row in rows:
            wr.writerow(row)
        fh.flush()
        st = " ".join(f"{r['p']}:{r['status']}" for r in rows)
        bad = any(r["status"] in ("fail", "error") or r.get("xcheck") == 0 for r in rows)
        if idx % 10 == 0 or bad:
            print(f"[{idx + 1}/{len(todo)}] {N}{c} {st} {rows[0].get('note', '')}", flush=True)
    fh.close()
    got = {(int(r["conductor"]), r["class"]) for r in csv.DictReader(open(part))}
    if got >= set(keys):
        os.replace(part, final)
        print(f"complete: {final}", flush=True)
        return True
    print(f"incomplete: {len(got)} of {len(keys)} classes in {part}", flush=True)
    return False


def make_all():
    global pari_glob
    pari = make_pari()
    setup(pari)
    pari_glob = pari
    return pari


def bound_shard(W, K):
    os.makedirs(OUTDIR, exist_ok=True)
    cls = load_classes()
    keys = {k for k in keys_bound(cls) if shard_of(k[0], K) == W}
    pari = make_all()
    run_keys(pari, cls, keys, f"{OUTDIR}/bound_{W}of{K}.csv", f"bound shard {W}/{K}")


def exclusion_certs(cls):
    """Classes with a certificate r_an <= 1: rows of padic_ub exclude_*of4.csv with cert = 1
    (request R17), rows of zeven low_0of1.csv with ran_cert = 1 and isog_ok = 1 (request R15),
    and rows of zeven cert_0of1.csv with mode nonvan and cert = 1 (L(E,1) != 0 for that curve,
    hence r_an = 0 for its class)."""
    ex = {}
    for f in sorted(glob.glob(UB_EXCLUDE)):
        for r in csv.DictReader(open(f)):
            if r["cert"] == "1":
                ex.setdefault((int(r["conductor"]), r["class"]), f"padic_ub:{r['method']}")
    lab2k = {}
    for k, rs in cls.items():
        for r in rs:
            lab2k[r["label"]] = k
    if os.path.exists(ZEVEN_LOW):
        for r in csv.DictReader(open(ZEVEN_LOW)):
            if r["ran_cert"] == "1" and r["isog_ok"] == "1":
                k = lab2k.get(r["rep"])
                if k is not None:
                    ex.setdefault(k, f"zeven_low:{r['mode']}")
    if os.path.exists(ZEVEN_CERT):
        for r in csv.DictReader(open(ZEVEN_CERT)):
            if r["mode"] == "nonvan" and r["cert"] == "1":
                k = lab2k.get(r["label"])
                if k is not None:
                    ex.setdefault(k, "zeven_cert:nonvan")
    return ex


def final_mode():
    need = sorted(glob.glob(UB_EXCLUDE))
    if len(need) != 4 or not os.path.exists(UB_COMPLETE) or not os.path.exists(ZEVEN_LOW):
        print(f"inputs missing: exclude files {need}, {UB_COMPLETE}, {ZEVEN_LOW}", flush=True)
        sys.exit(3)
    if glob.glob(f"{OUTDIR}/bound_*of4.csv.part") or len(glob.glob(f"{OUTDIR}/bound_*of4.csv")) != 4:
        print("bound shards not complete", flush=True)
        sys.exit(3)
    cls = load_classes()
    ex = exclusion_certs(cls)
    bound_rows = defaultdict(list)
    files = sorted(glob.glob(f"{OUTDIR}/bound_*of*.csv"))
    for f in files:
        for r in csv.DictReader(open(f)):
            bound_rows[(int(r["conductor"]), r["class"])].append(r)
    allk = {k for k in cls if k[0] <= NMAX}
    missing = sorted(k for k in allk if k not in ex and k not in bound_rows)
    print(f"classes {len(allk)}, exclusion certs {len(ex)}, with bound rows {len(bound_rows)}, "
          f"neither {len(missing)}", flush=True)
    if len(missing) > 300:
        print(f"refusing: {len(missing)} classes without any certificate (expected few)", flush=True)
        sys.exit(3)
    if missing:
        pari = make_all()
        fin = f"{OUTDIR}/bound_extra.csv"
        run_keys(pari, cls, set(missing), fin, "bound extra")
        for r in csv.DictReader(open(fin if os.path.exists(fin) else fin + ".part")):
            bound_rows[(int(r["conductor"]), r["class"])].append(r)
    summary(cls, ex, bound_rows, files)


def summary(cls, ex, bound_rows, files):
    res = {"bound_files": files, "classes": 0}
    allk = sorted(k for k in cls if k[0] <= NMAX)
    res["classes"] = len(allk)
    st = defaultdict(int)
    by_p = defaultdict(lambda: defaultdict(int))
    unproven = []
    cm = closed_ii = closed_i = 0
    xbad = []
    for k in allk:
        rows = bound_rows.get(k, [])
        if rows and rows[0]["status"] == "cm":
            cm += 1
            continue
        if k in ex:
            closed_i += 1
            continue
        if not rows:
            unproven.append((k, "", "no row"))
            continue
        ps = {int(r["p"]): r for r in rows}
        if set(ps) != set(PRIMES):
            unproven.append((k, "", "rows " + ",".join(sorted(map(str, ps)))))
            continue
        okc = True
        for p, r in sorted(ps.items()):
            st[r["status"]] += 1
            by_p[p][r["status"]] += 1
            if r["status"] in ("bad", "ss", "red", "bound"):
                if r["status"] == "red" and r["red_ok"] != "1":
                    okc = False
                    unproven.append((k, p, "red without red_ok"))
                if r["status"] == "bound" and r["checks_ok"] != "1":
                    okc = False
                    unproven.append((k, p, "checks"))
                if r["status"] == "bound" and r["xcheck"] == "0":
                    xbad.append(f"{k[0]}{k[1]}:{p}")
                continue
            okc = False
            unproven.append((k, p, r["status"] + " " + r.get("note", "")))
        if okc:
            closed_ii += 1
    res.update({"cm_classes": cm, "closed_by_exclusion": closed_i, "closed_by_primes": closed_ii,
                "rows_by_status": dict(st),
                "by_p": {str(p): dict(v) for p, v in sorted(by_p.items())},
                "xcheck_disagree": xbad, "unproven_pairs": len(unproven)})
    if os.path.exists(UB_COMPLETE):
        comp = json.load(open(UB_COMPLETE))
        res["completeness"] = {k: v for k, v in comp.items() if not isinstance(v, list)}
        res["completeness"]["within_class_mismatch"] = len(comp.get("within_class_mismatch", []))
        res["completeness"]["conductors_with_equal_traces_across_classes"] = len(
            comp.get("conductors_with_equal_traces_across_classes", []))
    # cross-check with padic_ub bound rows at the same prime
    ubx = {"compared": 0, "disagree": []}
    for f in sorted(glob.glob(UB_BOUND)):
        for r in csv.DictReader(open(f)):
            if r["cert"] != "1" or not r["p"] or int(r["p"]) > 31:
                continue
            k = (int(r["conductor"]), r["class"])
            mine = [x for x in bound_rows.get(k, []) if x["p"] == r["p"]]
            if not mine or mine[0]["label0"] != r["label0"]:
                continue
            ubx["compared"] += 1
            m = mine[0]
            if m["status"] != "bound" or (m["n"] == r["n"] and m["i"] == r["i"] and
                                          m["v_coef"] != r["v_coef"]):
                ubx["disagree"].append(f"{k[0]}{k[1]}:{r['p']}")
    res["padic_ub_crosscheck"] = ubx
    os.makedirs(OUTDIR, exist_ok=True)
    tmp = f"{OUTDIR}/summary.json.part"
    json.dump(res, open(tmp, "w"), indent=1)
    os.replace(tmp, f"{OUTDIR}/summary.json")
    tmp = f"{OUTDIR}/unproven.csv.part"
    with open(tmp, "w") as fh:
        fh.write("conductor,class,p,reason\n")
        for k, p, why in unproven:
            fh.write(f"{k[0]},{k[1]},{p},{why.strip()}\n")
    os.replace(tmp, f"{OUTDIR}/unproven.csv")
    print(json.dumps(res, indent=1))


def main():
    a = sys.argv[1:]
    if a and a[0] == "--labels":
        cls = load_classes()
        pari = make_all()
        for lab in a[1].split(","):
            for k, rs in cls.items():
                if f"{k[0]}{k[1]}" == lab or lab in [r["label"] for r in rs]:
                    for row in bound_class(pari, k[0], k[1], rs):
                        print({f: row[f] for f in FIELDS if row.get(f, "") != ""}, flush=True)
        return
    if a and a[0] == "final":
        return final_mode()
    if len(a) == 3 and a[0] == "bound":
        return bound_shard(int(a[1]), int(a[2]))
    print(__doc__)
    sys.exit(2)


if __name__ == "__main__":
    main()
