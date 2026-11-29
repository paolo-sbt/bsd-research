#!/usr/bin/env python3
"""Certified bound ord_{T=0} L_p(E_0,T) <= r_an(E) for the isogeny classes of conductor < 10^4.

For every isogeny class of conductor N < 10^4 one of two certificates is produced.

(i) Exclusion, r_an <= 1 (mode `exclude`).
    w = +1: L(E,1)/Omega^+ != 0 exactly, as the rational number x^+([0]-[oo]) of the plus
            modular symbol of the class (data/modsym_classes.csv, or msfromell(E,1) here).
    w = -1: Lambda'(E,1) != 0 by interval evaluation of
            Lambda^(k)(1) = (1 + w(-1)^k) sum_n a_n G_k(2 pi n / sqrt N),  k = 1,
            with explicit truncation and rounding bounds (class Cert of scripts/zeven_cert.py).
            Since L(E,1) = 0 when w = -1, Lambda'(1) = sqrt(N) (2 pi)^{-1} L'(E,1).
    The root number w is ellrootno (product of exact local root numbers).

(ii) Bound (mode `bound`), for the classes with numerical r_an >= 2.
    A curve E_0 of the class and a prime p >= 5 with p not dividing N and a_p != 0 mod p
    (good ordinary reduction).  No CM: three Frobenius elements certify that rho_{E_0,p} mod p
    is onto GL_2(F_p) (see `surj`).  CM: j(E_0) is the j-invariant of the maximal order O_K
    (End(E_0) = O_K) and p is split in K.  Then an index i <= 2 (w = +1) or i <= 3 (w = -1)
    with the T^i coefficient of L_p(E_0,T) certified non-zero.

Coefficients of L_p (Mazur-Tate-Teitelbaum measure).  phi(r) = x^+([r]-[oo]) is the plus
modular symbol of E_0 (msfromell(E_0,1), values in Q), rescaled by a power of p so that its
values on the Z[Gamma_0(N)]-generators of Div^0(P^1(Q)) (mspathgens; mseval(M,x)) are
p-integral; then phi(Div^0) is in Z_(p).  alpha is the unit root of X^2 - a_p X + p in Z_p and
    mu(a + p^m Z_p) = alpha^{-m} phi(a/p^m) - alpha^{-m-1} phi(a/p^{m-1})
is a Z_p-valued measure on Z_p^*.  With u = 1 + p and <x> = u^{s(x)},
    L_p(T) = int_{Z_p^*} (1+T)^{s(x)} dmu(x),   a_i(L_p) = int binom(s(x), i) dmu(x).
Riemann sum at level n: on U = w(a) u^j (1 + p^n Z_p) (w = Teichmuller, 0 <= j < p^{n-1}) one
has s(x) in j + p^{n-1} Z_p, and
    P_n(T) = sum_{a,j} mu(U) (1+T)^j,   a_i(P_n) = sum_{a,j} mu(U) binom(j, i).
Error bound.  binom(j + p^{n-1} t, i) - binom(j, i) = sum_{k=1}^{i} binom(j, i-k) binom(p^{n-1} t, k)
and v_p(binom(p^{n-1} t, k)) >= n-1-v_p(k) = n-1 for 1 <= k < p.  Integrating a function with
values in p^{n-1} Z_p against a Z_p-valued measure gives an element of p^{n-1} Z_p, hence
    a_i(L_p) = a_i(P_n)  mod p^{n-1}   for 0 <= i < p.
So v_p(a_i(P_n)) < n-1 certifies a_i(L_p) != 0 (and v_p(a_i(L_p)) = v_p(a_i(P_n))).
Rescaling phi by a non-zero constant, or changing E_0 inside its class, multiplies L_p by a
non-zero constant and does not change ord_{T=0}.
Checks made at every level used (they test the T_p-eigen property on the paths evaluated):
    sum_{k<p} mu(a + k p^{n-1} + p^n Z_p) = mu(a + p^{n-1} Z_p)  for all a prime to p,
    a_0(P_n) = (1 - 1/alpha)^2 phi(0)   mod p^n.

Usage (from bsd-research/; one process, nbthreads 1, stack from STACK_MB or PARI_STACK_MB):
    python3 scripts/padic_ub.py bound W K      -> data/padic_ub/bound_<W>of<K>.csv
    python3 scripts/padic_ub.py exclude W K    -> data/padic_ub/exclude_<W>of<K>.csv
        (classes with crc32(str(N)) % K == W; .part until complete; resumable from the .part file;
         `bound` takes the classes with numerical r_an >= 2 and those in bound_extra.csv,
         `exclude` the classes with numerical r_an <= 1)
    python3 scripts/padic_ub.py all W K        -> both of the above for shard W of K
    python3 scripts/padic_ub.py complete       -> data/padic_ub/complete.json
    python3 scripts/padic_ub.py summary        -> data/padic_ub/summary.json, unproven.csv
    python3 scripts/padic_ub.py --labels L1,L2 (direct test of the bound, writes nothing)
"""
import csv, glob, json, os, sys, time, zlib
from collections import defaultdict

import cypari2

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

OUTDIR = "data/padic_ub"
VERIF = "data/bsd_verification.csv"
MODSYM = "data/modsym_classes.csv"
ECDATA = "data/external/ecdata/allbsd.00000-09999"
EXTRA = "data/padic_ub/bound_extra.csv"   # optional: further classes (conductor,class) for `bound`
NMAX = 9999
PRIMES_P = [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
MAX_EVAL = 40000          # largest p^n used in a Riemann sum
ELL_MAX = 20000           # Frobenius primes searched for the surjectivity certificate

# Class number one imaginary quadratic orders: discriminant D of the order and j-invariant.
# (Cox, Primes of the form x^2+ny^2, Theorem 7.30 and Section 12; Silverman, Advanced Topics,
# Appendix A, Section 3.)  Fundamental D <=> the order is maximal.
CM_J = {0: -3, 1728: -4, -3375: -7, 8000: -8, -32768: -11, 54000: -12, 287496: -16,
        -884736: -19, -12288000: -27, 16581375: -28, -884736000: -43,
        -147197952000: -67, -262537412640768000: -163}
FUNDAMENTAL = {-3, -4, -7, -8, -11, -19, -43, -67, -163}

GP_CODE = r"""
mtt_phi(M,xs,p,m)=my(q=p^m);vector(q,r,if(r%p,mseval(M,xs,[oo,r/q]),0));

mtt_run(M,xs,p,n,imax,ap)={
  my(K=n,Q=p^K,q=p^n,q1=p^(n-1),al,alinv,F2,F1,F0,mu,muq,c,w,uj,r,u=1+p,ok=1,phi0,chk);
  al=[z|z<-polrootspadic('X^2-ap*'X+p,p,K+4),valuation(z,p)==0];
  if(#al!=1,error("unit root"));
  al=Mod(truncate(al[1]),Q); alinv=1/al;
  F2=mtt_phi(M,xs,p,n); F1=mtt_phi(M,xs,p,n-1);
  phi0=mseval(M,xs,[oo,0]);
  if(n>=2,F0=if(n>=3,mtt_phi(M,xs,p,n-2),0));
  mu=vector(q,r,if(r%p,alinv^n*F2[r]-alinv^(n+1)*F1[(r-1)%q1+1],0));
  muq=vector(q1,r,if(r%p,alinv^(n-1)*F1[r]-alinv^n*if(n>=3,F0[(r-1)%(q1/p)+1],phi0),0));
  for(r=1,q1,if(r%p,chk=sum(k=0,p-1,mu[r+k*q1]); if(chk!=muq[r],ok=0)));
  c=vector(imax+1,i,Mod(0,Q));
  for(a=1,p-1,
    w=Mod(lift(teichmuller(a+O(p^n))),q); uj=w;
    for(j=0,q1-1, r=lift(uj); for(i=0,imax,c[i+1]+=mu[r]*binomial(j,i)); uj*=u));
  if(c[1]!=(1-alinv)^2*phi0,ok=0);
  [ok,[lift(t)|t<-c],lift(al)];
}
"""


def pari_stack_mb():
    mb = int(os.environ.get("STACK_MB", os.environ.get("PARI_STACK_MB", "3000")))
    return min(mb, 3686)


def make_pari():
    pari = cypari2.Pari()
    pari.allocatemem(256 * 10 ** 6, pari_stack_mb() * 10 ** 6, silent=True)
    pari.default("nbthreads", 1)
    pari('default(datadir,"data/external/data")')
    for chunk in GP_CODE.strip().split("\n\n"):
        pari("".join(line.strip() for line in chunk.splitlines()))
    return pari


def vp(x, p):
    if x == 0:
        return 10 ** 9
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def load_classes():
    """(N, class letters) -> list of rows of bsd_verification.csv, sorted by curve number."""
    cls = defaultdict(list)
    for r in csv.DictReader(open(VERIF)):
        N = r["conductor"]
        lab = r["label"]
        c = lab[len(N):].rstrip("0123456789")
        cls[(int(N), c)].append(r)
    for k, rs in cls.items():
        rs.sort(key=lambda r: int(r["label"][len(str(k[0])) + len(k[1]):]))
    return cls


def surj(pari, E, N, p):
    """Frobenius witnesses that rho_{E,p} mod p is onto GL_2(F_p), p >= 5.
    s1: t != 0 and t^2-4d a non-square (excludes Borel and normaliser of split Cartan);
    s2: t != 0 and t^2-4d a non-zero square (excludes normaliser of non-split Cartan);
    s3: u = t^2/d not in {0,1,2,4} and u^2-3u+1 != 0 (projective order not in {1,..,5}:
        excludes projective image A4, S4, A5).  det is onto F_p^* (cyclotomic character)."""
    w1 = w2 = w3 = None
    for l in pari.primes([2, ELL_MAX]):
        l = int(l)
        if N % l == 0 or l == p:
            continue
        a = int(pari.ellap(E, l))
        t, d = a % p, l % p
        disc = (t * t - 4 * d) % p
        ks = int(pari.kronecker(disc, p))
        if w1 is None and t and ks == -1:
            w1 = (l, a)
        if w2 is None and t and ks == 1:
            w2 = (l, a)
        if w3 is None:
            u = t * t * pow(d, -1, p) % p
            if u not in (0, 1, 2, 4) and (u * u - 3 * u + 1) % p:
                w3 = (l, a)
        if w1 and w2 and w3:
            return [w1, w2, w3]
    return None


FIELDS_B = ["conductor", "class", "label0", "cm_disc", "w", "imax", "p", "ap", "n", "prec",
            "i", "v_coef", "coef_mod", "scale_vp", "checks_ok", "surj_witness", "tried", "cert",
            "msdim", "seconds", "note"]


def bound_class(pari, N, c, rows):
    t0 = time.time()
    out = {"conductor": N, "class": c, "cert": 0, "note": ""}
    curves = []
    for r in rows:
        E = pari.ellinit([int(x) for x in r["ainvs"].strip("[]").split(",")])
        curves.append((r["label"], E))
    j0 = pari("(E)->E.j")(curves[0][1])
    D = None
    if j0.type() == "t_INT" and int(j0) in CM_J:
        D = CM_J[int(j0)]
    E0lab, E0 = curves[0]
    if D is not None:
        pick = None
        for lab, E in curves:
            j = pari("(E)->E.j")(E)
            if j.type() == "t_INT" and int(j) in CM_J and CM_J[int(j)] in FUNDAMENTAL:
                pick = (lab, E, CM_J[int(j)])
                break
        if pick is None:
            out.update({"label0": "", "cm_disc": D, "note": "no curve with CM by O_K"})
            out["seconds"] = f"{time.time() - t0:.2f}"
            return out
        E0lab, E0, D = pick
    out["label0"] = E0lab
    out["cm_disc"] = D if D is not None else 0
    assert int(pari.ellglobalred(E0)[0]) == N
    w = int(pari.ellrootno(E0))
    out["w"] = w
    imax = 2 if w == 1 else 3
    out["imax"] = imax
    Mx = pari.msfromell(E0, 1)
    M, x = Mx[0], Mx[1]
    out["msdim"] = int(pari.msdim(M))
    tried = []
    for p in PRIMES_P:
        if N % p == 0:
            continue
        ap = int(pari.ellap(E0, p))
        if ap % p == 0:
            tried.append(f"{p}:ss")
            continue
        if D is None:
            wit = surj(pari, E0, N, p)
            if wit is None:
                tried.append(f"{p}:nosurj")
                continue
            witness = ";".join(f"{l}:{a}" for l, a in wit)
        else:
            if int(pari.kronecker(D, p)) != 1:
                tried.append(f"{p}:inert")
                continue
            witness = f"split({D})"
        S = pari.mseval(M, x)
        scale = -min(int(pari.valuation(s, p)) for s in S if s != 0)
        xs = x * pari(p) ** scale
        n = 3
        while p ** n <= MAX_EVAL:
            ok, coef, al = pari("mtt_run")(M, xs, p, n, imax, ap)
            coef = [int(t) for t in coef]
            if int(ok) != 1:
                out["note"] = f"check failed p={p} n={n}"
                out["tried"] = " ".join(tried + [f"{p}:checkfail"])
                out["seconds"] = f"{time.time() - t0:.2f}"
                return out
            for i in range(imax + 1):
                v = vp(coef[i], p)
                if v < n - 1:
                    out.update({"p": p, "ap": ap, "n": n, "prec": f"{p}^{n - 1}", "i": i,
                                "v_coef": v, "coef_mod": coef[i] % p ** (n - 1), "scale_vp": scale,
                                "checks_ok": 1, "surj_witness": witness, "cert": 1})
                    out["tried"] = " ".join(tried + [f"{p}:ok"])
                    out["seconds"] = f"{time.time() - t0:.2f}"
                    return out
            n += 1
        tried.append(f"{p}:prec")
    out["tried"] = " ".join(tried)
    out["note"] = "no certificate"
    out["seconds"] = f"{time.time() - t0:.2f}"
    return out


FIELDS_E = ["conductor", "class", "label", "w", "method", "value_lo", "value_hi", "M", "J",
            "cert", "seconds", "note"]


def exclude_class(pari, cert, N, c, rows, msrow):
    from zeven_cert import lo_f, hi_f, nonzero, choose_M
    from mpmath import iv
    t0 = time.time()
    rep = rows[0]
    E = pari.ellinit([int(x) for x in rep["ainvs"].strip("[]").split(",")])
    assert int(pari.ellglobalred(E)[0]) == N
    w = int(pari.ellrootno(E))
    out = {"conductor": N, "class": c, "label": rep["label"], "w": w, "cert": 0, "note": ""}
    if w == 1:
        out["method"] = "modsym"
        val = None
        if msrow is not None and msrow["symbol_0_oo_plus"] and not msrow["symbol_0_oo_plus"].startswith("error"):
            val = msrow["symbol_0_oo_plus"]
            out["note"] = "modsym_classes.csv"
        else:
            Mx = pari.msfromell(E, 1)
            val = str(pari.mseval(Mx[0], Mx[1], "[0,oo]"))
            out["note"] = "msfromell"
        out["value_lo"] = out["value_hi"] = val
        out["cert"] = int(val != "0")
    else:
        out["method"] = "lprime"
        M = choose_M(N, 1)
        an = [int(t) for t in pari.ellan(E, M)]
        val, M, J = cert.lam_sum(N, 1, an)
        lam = 2 * val
        out.update({"value_lo": lo_f(lam), "value_hi": hi_f(lam), "M": M, "J": J,
                    "cert": int(bool(nonzero(lam)))})
    out["seconds"] = f"{time.time() - t0:.2f}"
    return out


def shard_of(N, K):
    """Stable shard key (K10): CRC-32 of the decimal conductor, mod K. Balances the
    highly composite levels (slow msfromell) better than N mod K."""
    return zlib.crc32(str(N).encode()) % K


def run_shard(mode, W, K):
    os.makedirs(OUTDIR, exist_ok=True)
    final = f"{OUTDIR}/{mode}_{W}of{K}.csv"
    part = final + ".part"
    fields = FIELDS_B if mode == "bound" else FIELDS_E
    done = set()
    if os.path.exists(part):
        for r in csv.DictReader(open(part)):
            done.add((int(r["conductor"]), r["class"]))
    cls = load_classes()
    ms = {(int(r["conductor"]), r["class"]): r for r in csv.DictReader(open(MODSYM))}
    extra = set()
    if mode == "bound" and os.path.exists(EXTRA):
        extra = {(int(r["conductor"]), r["class"]) for r in csv.DictReader(open(EXTRA))}
    keys = []
    for k, rs in sorted(cls.items()):
        if shard_of(k[0], K) != W or k[0] > NMAX:
            continue
        high = max(int(r["r_an"]) for r in rs) >= 2
        if (mode == "bound") == high or k in extra:
            keys.append(k)
    todo = [k for k in keys if k not in done]
    print(f"{mode} shard {W}/{K}: {len(keys)} classes, {len(todo)} to do", flush=True)
    pari = make_pari()
    cert = None
    if mode == "exclude":
        from zeven_cert import Cert
        cert = Cert()
    new = not os.path.exists(part)
    fh = open(part, "a", newline="")
    wr = csv.DictWriter(fh, fieldnames=fields)
    if new:
        wr.writeheader()
    for idx, k in enumerate(todo):
        N, c = k
        try:
            if mode == "bound":
                row = bound_class(pari, N, c, cls[k])
            else:
                row = exclude_class(pari, cert, N, c, cls[k], ms.get(k))
        except cypari2.PariError as ex:
            row = {"conductor": N, "class": c, "cert": 0, "note": f"error: {str(ex)[:80]}"}
        wr.writerow(row)
        fh.flush()
        if idx % 25 == 0 or row.get("cert") != 1:
            print(f"[{idx + 1}/{len(todo)}] {N}{c} cert={row.get('cert')} {row.get('seconds', '')}s "
                  f"{row.get('note', '')}", flush=True)
    fh.close()
    n_rows = sum(1 for _ in csv.DictReader(open(part)))
    if n_rows == len(keys):
        os.replace(part, final)
        print(f"complete: {final}", flush=True)
    else:
        print(f"incomplete: {n_rows} of {len(keys)} rows in {part}", flush=True)


def complete_mode():
    """Cross-check the list of isogeny classes of conductor < 10^4 between ecdata (allbsd),
    PARI's elldata (ellsearch), bsd_verification.csv and modsym_classes.csv; and check that the
    classes of one conductor have pairwise different Frobenius traces (distinct L-series)."""
    pari = make_pari()
    A = defaultdict(set)
    acurves = {}
    for line in open(ECDATA):
        f = line.split()
        N, c, k, ainvs = int(f[0]), f[1], f[2], f[3]
        if N <= NMAX:
            A[N].add(c)
            acurves[f"{N}{c}{k}"] = ainvs.replace(" ", "")
    cls = load_classes()
    C = defaultdict(set)
    ccurves = {}
    for (N, c), rs in cls.items():
        C[N].add(c)
        for r in rs:
            ccurves[r["label"]] = r["ainvs"].replace(" ", "")
    B = defaultdict(set)
    bcurves = {}
    for N in range(1, NMAX + 1):
        for e in pari.ellsearch(N):
            lab = str(e[0])
            cl = lab[len(str(N)):].rstrip("0123456789")
            B[N].add(cl)
            bcurves[lab] = str(e[1]).replace(" ", "")
    ms = defaultdict(set)
    for r in csv.DictReader(open(MODSYM)):
        ms[int(r["conductor"])].add(r["class"])
    res = {"classes_ecdata": sum(len(v) for v in A.values()),
           "classes_elldata": sum(len(v) for v in B.values()),
           "classes_verification": sum(len(v) for v in C.values()),
           "curves_ecdata": len(acurves), "curves_elldata": len(bcurves),
           "curves_verification": len(ccurves)}
    res["class_sets_equal"] = all(A[N] == B[N] == C[N] for N in range(1, NMAX + 1))
    res["curve_sets_equal"] = set(acurves) == set(bcurves) == set(ccurves)
    res["ainvs_agree"] = all(acurves[l] == bcurves[l] == ccurves[l] for l in acurves
                             if l in bcurves and l in ccurves)
    # modsym_classes: every class with w = +1, plus 5077a (w = -1, r_an = 3)
    wplus = defaultdict(set)
    for (N, c), rs in cls.items():
        if rs[0]["root_number"] == "1" or max(int(r["r_an"]) for r in rs) >= 3:
            wplus[N].add(c)
    res["modsym_equals_wplus_plus_ran3"] = all(ms[N] == wplus[N] for N in range(1, NMAX + 1))
    # isogeny invariants: within a class equal a_l (l < 200, l prime to N); across classes of
    # one conductor some a_l differs (different newforms)
    bad_within, bad_across = [], []
    ap_of = pari("(E,N)->[if(N%l,ellap(E,l),0)|l<-primes([2,200])]")
    byN = defaultdict(list)
    for (N, c), rs in sorted(cls.items()):
        vecs = []
        for r in rs:
            E = pari.ellinit([int(x) for x in r["ainvs"].strip("[]").split(",")])
            if int(pari.ellglobalred(E)[0]) != N:
                bad_within.append(r["label"] + ":conductor")
            vecs.append(str(ap_of(E, N)))
        if len(set(vecs)) != 1:
            bad_within.append(f"{N}{c}")
        byN[N].append(vecs[0])
    for N, vs in byN.items():
        if len(set(vs)) != len(vs):
            bad_across.append(N)
    res["within_class_mismatch"] = bad_within
    res["conductors_with_equal_traces_across_classes"] = bad_across
    res["note"] = ("Equality of the three tables and of the traces is a cross-check of the "
                   "list; it is not by itself a proof that no class is missing.")
    os.makedirs(OUTDIR, exist_ok=True)
    tmp = f"{OUTDIR}/complete.json.part"
    json.dump(res, open(tmp, "w"), indent=1)
    os.replace(tmp, f"{OUTDIR}/complete.json")
    print(json.dumps({k: v for k, v in res.items() if not isinstance(v, list)}, indent=1))
    print("within_class_mismatch", len(bad_within), "across", len(bad_across))


def summary_mode():
    cls = load_classes()
    got = {}
    for f in sorted(glob.glob(f"{OUTDIR}/bound_*of*.csv")) + sorted(glob.glob(f"{OUTDIR}/exclude_*of*.csv")):
        kind = "bound" if "bound_" in f else "exclude"
        for r in csv.DictReader(open(f)):
            k = (int(r["conductor"]), r["class"])
            if r["cert"] == "1":
                got[k] = (kind, r)
            else:
                got.setdefault(k, (kind + "_fail", r))
    res = {"classes": len(cls), "with_row": len(got)}
    res["bound_cert"] = sum(1 for v in got.values() if v[0] == "bound")
    res["exclude_cert"] = sum(1 for v in got.values() if v[0] == "exclude")
    unproven = sorted(k for k in cls if k not in got or got[k][0].endswith("_fail"))
    res["unproven"] = len(unproven)
    bp = defaultdict(int)
    for v in got.values():
        if v[0] == "bound":
            bp[f"p={v[1]['p']},i={v[1]['i']},w={v[1]['w']}"] += 1
    res["bound_by_p_i_w"] = dict(sorted(bp.items()))
    os.makedirs(OUTDIR, exist_ok=True)
    tmp = f"{OUTDIR}/summary.json.part"
    json.dump(res, open(tmp, "w"), indent=1)
    os.replace(tmp, f"{OUTDIR}/summary.json")
    tmp = f"{OUTDIR}/unproven.csv.part"
    with open(tmp, "w") as fh:
        fh.write("conductor,class,reason\n")
        for k in unproven:
            fh.write(f"{k[0]},{k[1]},{got[k][1].get('note', '') if k in got else 'no row'}\n")
    os.replace(tmp, f"{OUTDIR}/unproven.csv")
    print(json.dumps(res, indent=1))


def main():
    a = sys.argv[1:]
    if a and a[0] == "--labels":
        cls = load_classes()
        want = a[1].split(",")
        pari = make_pari()
        for lab in want:
            for k, rs in cls.items():
                if lab in [r["label"] for r in rs] or f"{k[0]}{k[1]}" == lab:
                    print(bound_class(pari, k[0], k[1], rs), flush=True)
        return
    if a and a[0] == "complete":
        return complete_mode()
    if a and a[0] == "summary":
        return summary_mode()
    if len(a) == 3 and a[0] in ("bound", "exclude"):
        return run_shard(a[0], int(a[1]), int(a[2]))
    if len(a) == 3 and a[0] == "all":
        run_shard("bound", int(a[1]), int(a[2]))
        return run_shard("exclude", int(a[1]), int(a[2]))
    print(__doc__)
    sys.exit(2)


if __name__ == "__main__":
    main()
