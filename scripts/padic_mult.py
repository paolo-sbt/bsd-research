#!/usr/bin/env python3
"""Certificates at odd multiplicative primes for the isogeny classes of conductor < 10^4.

For every isogeny class with numerical r_an >= 2 (bsd_verification.csv; plus the classes listed in
data/padic_mult/extra.csv, e.g. classes whose exclusion certificate r_an <= 1 failed) and every odd
prime p with p || N, one row:  certificate (ii) or the reason why there is none.

Conventions.  E_0 = first curve of the class, w = ellrootno(E_0), rho = 2 (w = +1) or 3 (w = -1),
a_p = ellap(E_0, p) in {+1, -1}, e = 1 if a_p = +1 else 0, imax = rho + e.

Image certificate (DIV hypothesis: image of rho_{E,p} contains SL_2(Z_p)).
  p >= 5: three Frobenius witnesses that rho_{E_0,p} mod p is onto GL_2(F_p) (surj of
          scripts/padic_ub.py).
  p = 3:  (a) rho mod 3 onto GL_2(F_3): the 3-division polynomial psi_3 is irreducible over Q, its
          resolvent cubic has no rational root and disc(psi_3) is not a square (Galois group S_4 =
          PGL_2(F_3) on the four lines of E[3]; with det onto F_3^* this gives GL_2(F_3));
          (b) rho mod 9 onto GL_2(Z/9): for every proper subgroup H of GL_2(Z/9) with H K = G
          (data/padic_mult/gl2_9.json, scripts/gl2_9.py) a prime l not dividing 3N with
          (a_l mod 9, l mod 9) not in TD(H).
  A p-isogeny in the class (ellisomat degree divisible by p) means E[p] is reducible: no (ii).

Coefficients.  phi = plus modular symbol of E_0 (msfromell(E_0,1)) scaled so that its values on
the generators mspathgens are coprime integers; then phi is Z-valued on Div^0(P^1(Q)).  At p || N
the Hecke polynomial at p is X - a_p, alpha = a_p, and
    mu(a + p^m Z_p) = a_p^{-m} phi({oo, a/p^m}) = a_p^m phi({oo, a/p^m})
is a Z_p-valued measure on Z_p (U_p phi = a_p phi gives the distribution relation).
Riemann sum at level n (scripts/mtt_mult.c): a_i(P_n) = sum_{a,j} mu(w(a) u^j + p^n Z_p) binom(j,i),
u = 1 + p.  Error: on that ball s(x) = j + p^{n-1} t, t in Z_p, and
binom(j + p^{n-1}t, i) - binom(j, i) = sum_{k=1}^{i} binom(j, i-k) binom(p^{n-1} t, k), where
binom(p^{n-1} t, k) = (p^{n-1} t / k) binom(p^{n-1} t - 1, k - 1) has valuation >= n-1-v_p(k).
Hence a_i(L_p) = a_i(P_n) mod p^{n-1-m_i}, m_i = max_{1<=k<=i} v_p(k) (m_0 = 0), and
v_p(a_i(P_n)) < n-1-m_i certifies a_i(L_p) != 0.

Usage (from bsd-research/; one process; nbthreads 1; stack from STACK_MB / PARI_STACK_MB):
    python3 scripts/padic_mult.py run W K      -> data/padic_mult/pairs_<W>of<K>.csv (.part, resumable)
        classes with crc32(str(N)) % K == W (stable key, K10)
    python3 scripts/padic_mult.py summary      -> data/padic_mult/summary.json, uncertified.csv
    python3 scripts/padic_mult.py --labels 5077a,389a   (direct test, writes nothing)
"""
import csv, glob, json, os, subprocess, sys, time, zlib
from collections import defaultdict
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cypari2
from padic_ub import load_classes, surj, pari_stack_mb, vp

OUTDIR = "data/padic_mult"
EXTRA = "data/padic_mult/extra.csv"
GL29 = "data/padic_mult/gl2_9.json"
CSRC = "scripts/mtt_mult.c"
CBIN = None             # compiled at start into the system temporary directory (not in the tree)
NMAX = 9999
QMAX = 1.2e8           # largest p^n used in a Riemann sum
ELL_MAX = 20000


def make_pari():
    pari = cypari2.Pari()
    pari.allocatemem(256 * 10 ** 6, pari_stack_mb() * 10 ** 6, silent=True)
    pari.default("nbthreads", 1)
    pari('default(datadir,"data/external/data")')
    pari("mtt_tab(M,x,P)=vector(#P,i,mseval(M,x,P[i]))")
    return pari


def build_binary():
    global CBIN
    import hashlib, tempfile
    os.makedirs(OUTDIR, exist_ok=True)
    h = hashlib.sha256(open(CSRC, "rb").read()).hexdigest()[:16]
    CBIN = os.path.join(tempfile.gettempdir(), f"mtt_mult_{h}_{os.getpid()}.bin")
    subprocess.check_call(["cc", "-O2", "-o", CBIN, CSRC])


def factor(n):
    f, d = [], 2
    while d * d <= n:
        if n % d == 0:
            e = 0
            while n % d == 0:
                n //= d
                e += 1
            f.append((d, e))
        d += 1
    if n > 1:
        f.append((n, 1))
    return f


def p1_elements(N):
    """List of (c, d) mod N, in the index order of mtt_mult.c (mixed radix over l^e || N)."""
    fs = factor(N)
    per = []
    for l, e in fs:
        P = l ** e
        el = [(ix, 1) for ix in range(P)] + [(1, l * t) for t in range(P // l)]
        per.append((P, el))
    out = []
    total = 1
    for P, el in per:
        total *= len(el)
    for idx in range(total):
        rem, c, d, mod = idx, 0, 0, 1
        for P, el in per:
            ci, di = el[rem % len(el)]
            rem //= len(el)
            # CRT combine
            c = crt(c, mod, ci, P)
            d = crt(d, mod, di, P)
            mod *= P
        out.append((c % N, d % N))
    return fs, out


def crt(a, m, b, n):
    if m == 1:
        return b % n
    t = (b - a) * pow(m, -1, n) % n
    return a + m * t


def sl2_lift(c, d, N):
    """Integers (a, b, c', d') with a d' - b c' = 1 and (c', d') = (c, d) mod N."""
    c1 = c if c % N else N
    k = 0 if d % N else 1
    while gcd(c1, d + k * N) != 1:
        k += 1
    d1 = d + k * N
    # a d1 - b c1 = 1
    g, x, y = egcd(d1, c1)
    assert g == 1
    return x, -y, c1, d1


def egcd(a, b):
    if b == 0:
        return (a, 1, 0)
    g, x, y = egcd(b, a % b)
    return (g, y, x - (a // b) * y)


def manin_table(pari, M, x, N):
    fs, els = p1_elements(N)
    paths = []
    for c, d in els:
        a, b, c1, d1 = sl2_lift(c, d, N)
        # g = [a b; c1 d1], path {g(0), g(oo)} = {b/d1, a/c1}
        paths.append(f"[{b}/{d1},{a}/{c1}]")
    P = pari("[" + ",".join(paths) + "]")
    vals = pari("mtt_tab")(M, x, P)
    return fs, [str(v) for v in vals]


def int_scale(pari, M, x):
    S = [pari(s) for s in pari.mseval(M, x)]
    den = 1
    for s in S:
        den = int(pari.lcm(den, pari.denominator(s)))
    xs = x * den
    S = [int(pari.numerator(s * den)) for s in S]
    g = 0
    for s in S:
        g = gcd(g, s)
    return xs / g if g else xs


def run_c(fs, tab, N, p, n, imax, ap):
    inp = f"{N} {p} {n} {imax} {ap}\n{len(fs)} " + " ".join(f"{l} {e}" for l, e in fs) + \
          f"\n{len(tab)} " + " ".join(tab) + "\n"
    out = subprocess.run([CBIN], input=inp, capture_output=True, text=True, check=True).stdout
    f = [int(t) for t in out.split()]
    return {"n": f[0], "dist_ok": f[1], "c0_ok": f[2], "phi0": f[3], "c": f[4:]}


def m_i(i, p):
    return max([vp(k, p) for k in range(1, i + 1)], default=0)


def psi3_s4(pari, E):
    """1 if Gal(psi_3) = S_4 (exact: irreducible quartic, resolvent cubic without rational root,
    non-square discriminant)."""
    f = pari.elldivpol(E, 3)
    f = f / pari.pollead(f)
    if len(pari.factor(f)[0]) != 1 or int(pari.factor(f)[1][0]) != 1 or int(pari.poldegree(f)) != 4:
        return 0
    co = [pari.polcoef(f, k) for k in range(5)]
    a, b, c, d = co[3], co[2], co[1], co[0]
    # resolvent cubic of x^4 + a x^3 + b x^2 + c x + d:  y^3 - b y^2 + (ac - 4d) y - (a^2 d - 4bd + c^2)
    R = pari(f"y^3 - ({b})*y^2 + (({a})*({c}) - 4*({d}))*y - (({a})^2*({d}) - 4*({b})*({d}) + ({c})^2)")
    if any(int(pari.poldegree(g)) == 1 for g in pari.factor(R)[0]):
        return 0
    D = pari.poldisc(f)
    return 0 if int(pari.issquare(D)) else 1


_GL = None


def mod9_witness(pari, E, N):
    global _GL
    if _GL is None:
        _GL = json.load(open(GL29))
    if _GL.get("H_with_no_missing_pair", 1) != 0 or not _GL.get("commutator_subgroup_is_SL2"):
        return None
    need = [set(tuple(t) for t in h["missing_tr_det"]) for h in _GL["H"]]
    wit = [None] * len(need)
    for l in pari.primes([2, ELL_MAX]):
        l = int(l)
        if (3 * N) % l == 0:
            continue
        pr = (int(pari.ellap(E, l)) % 9, l % 9)
        for k, s in enumerate(need):
            if wit[k] is None and pr in s:
                wit[k] = l
        if all(wit):
            return sorted(set(wit))
    return None


FIELDS = ["conductor", "class", "label0", "w", "rho", "p", "ap", "e", "imax", "image", "image_witness",
          "n", "prec", "i", "v_coef", "coef_mod", "checks_ok", "cert", "tried_levels", "seconds", "note"]


def class_rows(pari, N, c, rows):
    t0 = time.time()
    E0 = pari.ellinit([int(t) for t in rows[0]["ainvs"].strip("[]").split(",")])
    assert int(pari.ellglobalred(E0)[0]) == N
    w = int(pari.ellrootno(E0))
    rho = 2 if w == 1 else 3
    ps = [l for l, e in factor(N) if l > 2 and e == 1]
    out = []
    if not ps:
        return out
    iso = pari.ellisomat(E0)
    degs = set()
    if iso.type() == "t_VEC" and len(iso) >= 2:
        mat = iso[1]
        for r in range(len(mat)):
            for s in range(len(mat)):
                degs.add(int(mat[r, s]))
    Mx = None
    fs = tab = None
    for p in ps:
        ap = int(pari.ellap(E0, p))
        e = 1 if ap == 1 else 0
        row = {"conductor": N, "class": c, "label0": rows[0]["label"], "w": w, "rho": rho, "p": p,
               "ap": ap, "e": e, "imax": rho + e, "cert": 0, "note": ""}
        assert ap in (1, -1)
        if any(d % p == 0 for d in degs):
            row["image"] = "reducible"
            row["note"] = "p-isogeny in class: (ii) unavailable; (iii) needs p-isogeny descent"
        elif p >= 5:
            wit = surj(pari, E0, N, p)
            row["image"] = "surj_mod_p" if wit else "not_certified"
            row["image_witness"] = ";".join(f"{l}:{a}" for l, a in wit) if wit else ""
        else:
            s4 = psi3_s4(pari, E0)
            w9 = mod9_witness(pari, E0, N) if s4 else None
            row["image"] = "surj_mod_9" if (s4 and w9) else ("surj_mod_3_only" if s4 else "not_surj_mod_3")
            row["image_witness"] = ("psi3:S4;" + ",".join(map(str, w9))) if w9 else ("psi3:S4" if s4 else "")
        # coefficients (computed whenever possible, also for record when the image is not certified)
        if Mx is None:
            Mx = pari.msfromell(E0, 1)
            xs = int_scale(pari, Mx[0], Mx[1])
            fs, tab = manin_table(pari, Mx[0], xs, N)
        imax = rho + e
        n, levels = 2, []
        while p ** n <= QMAX:
            r = run_c(fs, tab, N, p, n, imax, ap)
            levels.append(n)
            if not (r["dist_ok"] and r["c0_ok"]):
                row["note"] += f" check failed n={n}"
                row["checks_ok"] = 0
                break
            row["checks_ok"] = 1
            hit = None
            for i in range(imax + 1):
                v = vp(r["c"][i], p)
                if v < n - 1 - m_i(i, p):
                    hit = (i, v)
                    break
            if hit:
                i, v = hit
                row.update({"n": n, "prec": f"{p}^{n - 1 - m_i(i, p)}", "i": i, "v_coef": v,
                            "coef_mod": r["c"][i] % p ** (n - 1 - m_i(i, p))})
                break
            n += 1
        row["tried_levels"] = ",".join(map(str, levels))
        if row.get("i", "") == "" and row["checks_ok"] == 1:
            row["note"] += " no coefficient certified within p^n <= QMAX"
        img_ok = row["image"] in ("surj_mod_p", "surj_mod_9")
        row["cert"] = int(img_ok and row.get("i", "") != "" and row.get("checks_ok") == 1)
        row["seconds"] = f"{time.time() - t0:.2f}"
        row["note"] = row["note"].strip()
        out.append(row)
    return out


def shard_of(N, K):
    return zlib.crc32(str(N).encode()) % K


def target_classes(cls):
    extra = set()
    if os.path.exists(EXTRA):
        extra = {(int(r["conductor"]), r["class"]) for r in csv.DictReader(open(EXTRA))}
    return sorted(k for k, rs in cls.items()
                  if k[0] <= NMAX and (max(int(r["r_an"]) for r in rs) >= 2 or k in extra)
                  and any(l > 2 and e == 1 for l, e in factor(k[0])))


def run_shard(W, K):
    build_binary()
    final = f"{OUTDIR}/pairs_{W}of{K}.csv"
    part = final + ".part"
    done = set()
    if os.path.exists(part):
        for r in csv.DictReader(open(part)):
            done.add((int(r["conductor"]), r["class"]))
    cls = load_classes()
    keys = [k for k in target_classes(cls) if shard_of(k[0], K) == W]
    todo = [k for k in keys if k not in done]
    print(f"shard {W}/{K}: {len(keys)} classes, {len(todo)} to do", flush=True)
    pari = make_pari()
    new = not os.path.exists(part)
    fh = open(part, "a", newline="")
    wr = csv.DictWriter(fh, fieldnames=FIELDS)
    if new:
        wr.writeheader()
    for idx, (N, c) in enumerate(todo):
        try:
            rows = class_rows(pari, N, c, cls[(N, c)])
        except (cypari2.PariError, subprocess.CalledProcessError) as ex:
            rows = [{"conductor": N, "class": c, "cert": 0, "note": f"error: {str(ex)[:80]}"}]
        for row in rows:
            wr.writerow(row)
        fh.flush()
        bad = [r for r in rows if r.get("cert") != 1]
        if idx % 10 == 0 or bad:
            print(f"[{idx + 1}/{len(todo)}] {N}{c} pairs={len(rows)} uncert={len(bad)} "
                  f"{rows[-1].get('seconds', '')}s", flush=True)
    fh.close()
    got = {(int(r["conductor"]), r["class"]) for r in csv.DictReader(open(part))}
    if got >= set(keys):
        os.replace(part, final)
        print(f"complete: {final}", flush=True)
    else:
        print(f"incomplete: {len(got)} of {len(keys)} classes in {part}", flush=True)


def summary_mode():
    cls = load_classes()
    keys = target_classes(cls)
    rows = defaultdict(list)
    files = sorted(glob.glob(f"{OUTDIR}/pairs_*of*.csv"))
    for f in files:
        for r in csv.DictReader(open(f)):
            rows[(int(r["conductor"]), r["class"])].append(r)
    exp_pairs = {(k, l) for k in keys for l, e in factor(k[0]) if l > 2 and e == 1}
    got_pairs = {}
    for k, rs in rows.items():
        for r in rs:
            if r.get("p"):
                got_pairs[(k, int(r["p"]))] = r
    unc = []
    for kp in sorted(exp_pairs):
        r = got_pairs.get(kp)
        if r is None or r["cert"] != "1":
            unc.append((kp, r))
    reason = defaultdict(int)
    for kp, r in unc:
        if r is None:
            reason["no row"] += 1
        elif r["image"] not in ("surj_mod_p", "surj_mod_9"):
            reason[f"image:{r['image']}"] += 1
        else:
            reason["coefficient"] += 1
    res = {"files": files, "classes": len(keys), "pairs_expected": len(exp_pairs),
           "pairs_with_row": sum(1 for kp in exp_pairs if kp in got_pairs),
           "pairs_certified": len(exp_pairs) - len(unc), "pairs_uncertified": len(unc),
           "uncertified_by_reason": dict(reason),
           "certified_by_i_minus_e": dict(defaultdict(int))}
    bi = defaultdict(int)
    for kp, r in got_pairs.items():
        if kp in exp_pairs and r["cert"] == "1":
            bi[f"rho={r['rho']},e={r['e']},i={r['i']}"] += 1
    res["certified_by_i_minus_e"] = dict(sorted(bi.items()))
    tmp = f"{OUTDIR}/summary.json.part"
    json.dump(res, open(tmp, "w"), indent=1)
    os.replace(tmp, f"{OUTDIR}/summary.json")
    tmp = f"{OUTDIR}/uncertified.csv.part"
    with open(tmp, "w") as fh:
        fh.write("conductor,class,p,image,note\n")
        for (k, p), r in unc:
            fh.write(f"{k[0]},{k[1]},{p},{r['image'] if r else ''},{(r['note'] if r else 'no row')}\n")
    os.replace(tmp, f"{OUTDIR}/uncertified.csv")
    print(json.dumps(res, indent=1))


def main():
    a = sys.argv[1:]
    if a and a[0] == "--labels":
        build_binary()
        cls = load_classes()
        pari = make_pari()
        for lab in a[1].split(","):
            for k, rs in cls.items():
                if f"{k[0]}{k[1]}" == lab:
                    for row in class_rows(pari, k[0], k[1], rs):
                        print(row, flush=True)
        return
    if a and a[0] == "summary":
        return summary_mode()
    if len(a) == 3 and a[0] == "run":
        return run_shard(int(a[1]), int(a[2]))
    print(__doc__)
    sys.exit(2)


if __name__ == "__main__":
    main()
