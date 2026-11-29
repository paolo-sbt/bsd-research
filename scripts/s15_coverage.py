#!/usr/bin/env python3
"""s15_coverage.py - coverage table for BSD, classes with 5000 <= N < 10000, r_an in {0,1}.

Implements research/s15/COVERAGE_SPEC.md. Run from the folder that contains bsd-research/.

  python3 bsd-research/scripts/s15_coverage.py --shard K [--nshards 4] [--limit M] [--redo] [--out DIR]
  python3 bsd-research/scripts/s15_coverage.py --merge [--out DIR]

Per shard K (conductor mod nshards == K) it writes, in DIR (default bsd-research/data/s15):
  coverage_K.csv    one row per (class, p in P_C)
  exceptions_K.csv  every row that is not closed without open inputs
  generic_K.csv     one row per class (rule for the primes outside P_C)
Files are written as *.part, one block per class, then renamed; the last line is `#complete`.
A re-run resumes from the *.part files. A class that errors or times out is written as an
exception row with code E-INPUT and the error text; it is never dropped.

Row status:
  closed       a rule applies, every hypothesis was checked, no GAP of the rule is unresolved
  conditional  a rule applies and its hypotheses were checked, but the listed GAP ids of the
               spec (column gaps) are unresolved: not part of the theorem until resolved
  exception    no rule closes the pair (column code)
Nothing is closed through an input that is missing: a missing input gives code E-INPUT.

Accepted gaps: data/s15_inputs/accepted_gaps.txt (one gap id per line, # comments). A conditional
row (and a conditional generic row) whose unresolved gaps are all listed there becomes closed; the
accepted ids are recorded in `note`. A row of the 2-part rule is closed only through rule P2r0,
which reads data/s15_inputs/p2_r0.csv (written by scripts/s15_p2.py): rank 0, pinned period,
exact descent (2-Selmer bound 0 beyond torsion) and ord_2 S_an = 0. Every other class gets E-P2.
"""
import argparse, ast, csv, glob, math, os, signal, sys, time
from fractions import Fraction

NMIN, NMAX = 5000, 9999
PER_CLASS_SECONDS = 120

# gap sets of the rules (ids of COVERAGE_SPEC.md Section 2 and 5)
GAPS = {
    "P2r0": ["S2LEM", "C5"],
    "P2r0e": ["S2LEM", "C5"],       # Lemma S2(e), Cassels pairing

    "A1": [], "A2": ["PREPRINT"], "A3": ["PREPRINT"], "A4": [],
    "B2": ["M1", "M2", "M3"],
    "C1": ["C1", "GZ1", "M1", "M2", "M3", "M4", "M4s"],
    "C10": ["C1", "M2", "C10", "M1", "M3", "M4", "M4s"],      # own gap id C10; never GZ1 (rank 0 variant)
    "CM0-3": [], "CM0_bad": ["CM"], "CM1s_good": [], "CM1s_bad": ["CM"],
    "CM1i": ["M1", "M3", "M4", "M4s", "GZ1"],
}
# Extra gap id Q1PIN: a rank 1 row whose v_an could not be computed from Lemma GZ1(g) because q_1 = j/g is not
# pinned (see s15_index.py); its v_an is then the numeric value of bsd_verification.csv.
# literature status recorded by the librarian (S15_INDEX Section 6): M11 closed (Manin constant 1,
# curve 1 optimal for N < 60000 except 990h), B2 closed (JSW 7.2.1(i) checked, allows p = 3),
# M5a citable via a secondary source (Mazur degrees quoted in arXiv:2209.03153): not a blocking gap,
# but every row whose rule uses irr(p) carries sec = M5a.
SEC_RULES = {"A1", "A3", "A4", "B2", "C1", "C10", "CM1i"}
# inputs resolved by the interval certificates of data/s15_inputs (see research/s15/INPUTS_RUN.md)
# (M4 = full saturation of the generator or a proved bound on its index, M4s = height window re-derived from a
# verified bound: neither is certified by any script, so every row that reads a pinned k keeps both)
RESOLVED_BY_CERT = {"M1", "M3"}
# gap id of the period formulas (AGM) behind every certificate that resolves M1 and M3
PERIOD_GAP = "C5"
# S16 saturation (data/s16_sat): a rank 1 row whose k and q_1 are pinned with a certified saturation and height
# enclosure drops M4, M4s, Q1PIN; it keeps R1CLEM + TH0 (Lemma R1c is proved under TH0), P1 (contract of
# ellratpoints) and, when the discriminant is negative (the pinned values use the area), C5A.
SAT_DROP = {"M4", "M4s", "Q1PIN"}
SAT_ADD = ["R1CLEM", "TH0", "P1"]


def sat_gaps(gaps, disc_neg):
    out = [g for g in gaps if g not in SAT_DROP]
    for g in SAT_ADD + (["C5A"] if disc_neg else []):
        if g not in out:
            out.append(g)
    return out


def drop_cert(gaps, cert):
    """remove the gaps resolved by the period certificate when it is available; the closure then
    depends on the period formulas, recorded by the gap id C5"""
    if not cert:
        return list(gaps)
    out = [g for g in gaps if g not in RESOLVED_BY_CERT]
    if len(out) < len(gaps) and PERIOD_GAP not in out:
        out.append(PERIOD_GAP)
    return out


# primes l for which an l-isogeny of a rational elliptic curve can exist (Mazur, Kenku)
MAZUR_PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 37, 43, 67, 163)


def pari_ctx():
    import cypari2
    pari = cypari2.Pari()
    pari.allocatemem(1 << 30, silent=True)
    pari("default(nbthreads,1)")
    return pari


def val(n, p):
    n = int(n)
    if n == 0:
        return 10 ** 6
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def fval(x, p):
    x = Fraction(x)
    return val(x.numerator, p) - val(x.denominator, p)


def primes_of(n):
    n = abs(int(n))
    out, q = set(), 2
    while q * q <= n:
        while n % q == 0:
            out.add(q)
            n //= q
        q += 1
    if n > 1:
        out.add(n)
    return out


def read_csv(path):
    if not os.path.exists(path):
        return []
    with open(path) as f:
        return list(csv.DictReader(l for l in f if not l.startswith("#")))


def read_accepted(path):
    """gap ids listed in the accepted-gaps file (one per line, # starts a comment)"""
    out = set()
    if os.path.exists(path):
        with open(path) as f:
            for line in f:
                t = line.split("#", 1)[0].strip()
                if t:
                    out.add(t)
    return out


def accept_gaps(status, rule, gaps, accepted):
    """conditional -> closed when every unresolved gap id is accepted. The 2-part rule other than
    P2r0 never closes. Returns (status, remaining gaps, accepted ids used)."""
    if status != "conditional" or not gaps:
        return status, gaps, []
    if rule.startswith("P2") and rule not in ("P2r0", "P2r0e", "P2r1"):
        return status, gaps, []
    if all(g in accepted for g in gaps):
        return "closed", [], list(gaps)
    return status, gaps, []


class Inputs:
    def __init__(self, small_dir="bsd-research/data/s15_inputs"):
        self.lb = {}
        for f in sorted(glob.glob("bsd-research/data/lbcert/lb_*.csv")):
            for r in read_csv(f):
                N = int(r["conductor"])
                if NMIN <= N <= NMAX:
                    self.lb[r["class"]] = r
        self.sel = {r["class"]: r for r in read_csv("bsd-research/data/sel10k/sel10k_2part.csv")}
        self.ver = {r["label"]: r for r in read_csv("bsd-research/data/bsd_verification.csv")
                    if NMIN <= int(r["conductor"]) <= NMAX}
        # interval certificates of data/s15_inputs (period_K.csv, index_K.csv, c10_K.csv)
        self.per, self.ix, self.c10 = {}, {}, {}
        for f in sorted(glob.glob("bsd-research/data/s15_inputs/period_*.csv")):
            for r in read_csv(f):
                self.per[r["class"]] = r
        for tag, dst in (("index", self.ix), ("c10", self.c10)):
            for f in sorted(glob.glob(f"bsd-research/data/s15_inputs/{tag}_*.csv")):
                for r in read_csv(f):
                    if r.get("pin") == "pinned" and r.get("status") == "ok":
                        q1 = None
                        if r.get("q1_pin") == "pinned" and r.get("q1_num") and r.get("q1_g"):
                            q1 = (int(r["q1_num"]), int(r["q1_g"]))
                        dst.setdefault(r["class"], []).append(
                            (int(r["D"]), int(r["I"]), int(r["sat_below"] or 0),
                             float(r["sat_index"]) if r["sat_index"] else 0.0, q1))
        # S16 saturation tables (scripts/s16_sat_merge.py); absent files change nothing
        self.sat, self.satD, self.ixsat = {}, {}, {}
        sdir = os.environ.get("S16_SAT_DIR", "bsd-research/data/s16_sat")
        if os.path.exists(os.path.join(sdir, "sat_all.csv")) and os.path.exists(os.path.join(sdir, "sat_all_D.csv")):
            self.sat = {r["class"]: r for r in read_csv(os.path.join(sdir, "sat_all.csv"))}
            for r in read_csv(os.path.join(sdir, "sat_all_D.csv")):
                sr = self.sat.get(r["class"])
                if sr and sr["sat_cert"] == "1" and r.get("k") and r.get("j"):
                    self.satD.setdefault(r["class"], {})[int(r["D"])] = (int(r["k"]), int(r["j"]))
            for c, dd in self.satD.items():
                old = {t[0]: t for t in self.ix.get(c, [])}
                new = []
                for D, (k, j) in sorted(dd.items(), key=lambda t: -t[0]):
                    sb = old[D][2:4] if D in old else (0, 0.0)
                    new.append([D, k, sb[0], sb[1], j])
                self.ixsat[c] = new       # completed with q_1 = (j, g) in run_class once g is known
        self.p2 = {r["class"]: r for r in read_csv(os.path.join(small_dir, "p2_r0.csv"))}
        self.p2_present = os.path.exists(os.path.join(small_dir, "p2_r0.csv"))
        self.accepted = read_accepted(os.path.join(small_dir, "accepted_gaps.txt"))
        self.hg = {}
        self.hg_files = 0
        for f in sorted(glob.glob("bsd-research/data/heegner_idx/hg_*.csv")):
            self.hg_files += 1
            for r in read_csv(f):
                self.hg[r["label"]] = r


def class_key(c):
    n = int("".join(ch for ch in c if ch.isdigit()))
    return (n, len(c), c)


def scope(inp):
    """classes (label, lbrow) with a certified j in {0,1}; and the uncertified ones"""
    ok, unc = [], []
    for c, r in inp.lb.items():
        j = int(r["j"]) if r["j"] not in ("", None) else -1
        cert = r["certified_nonzero"] == "1" and r["status"] == "ok"
        if cert and j in (0, 1):
            ok.append(c)
        elif not cert:
            unc.append(c)
    return sorted(ok, key=class_key), sorted(unc, key=class_key)


# ---------------------------------------------------------------- per-class invariants
def invariants(pari, c, lbr, inp):
    ainvs = ast.literal_eval(lbr["ainvs"])
    E0 = pari.ellinit(ainvs)
    E0 = pari.ellinit(pari.ellminimalmodel(E0))
    N = int(pari.ellglobalred(E0)[0])
    assert N == int(lbr["conductor"]), "conductor mismatch"
    r = int(lbr["j"])
    w = int(pari.ellrootno(E0))
    assert w == (1 if r == 0 else -1) and w == int(lbr["w"]), "root number mismatch"
    cmd = int(pari.elliscm(E0))
    fa = sorted(primes_of(N))
    sqfree = all(val(N, q) == 1 for q in fa)
    typ = "CM" if cmd else ("S" if sqfree else "NS")
    red, tam, vdisc = {}, {}, {}
    for q in fa:
        loc = pari.elllocalred(E0, q)
        f, kod, cq = int(loc[0]), int(loc[1]), int(loc[3])
        tam[q] = cq
        vdisc[q] = val(E0.disc(), q)
        if f == 1:
            red[q] = "split" if int(pari.ellap(E0, q)) == 1 else "nonsplit"
        else:
            red[q] = "add"
    cprod = 1
    for q in fa:
        cprod *= tam[q]
    iso = pari.ellisomat(E0)
    M = [[int(iso[1][i, j]) for j in range(len(iso[1]))] for i in range(len(iso[1]))]
    isoprimes = set()
    for row in M:
        for d in row:
            isoprimes |= primes_of(d)
    tors_orders, tors_cls_primes = [], set()
    ncurves = len(iso[0])
    # iso[0][k] = [a-invariants-of-curve-k, isogeny data...]; elltors on each curve
    curves = []
    for k in range(ncurves):
        av = iso[0][k][0]
        Ek = pari.ellinit(av)
        curves.append(Ek)
        tk = int(pari.elltors(Ek)[0])
        tors_orders.append(tk)
        tors_cls_primes |= primes_of(tk)
    T0 = int(pari.elltors(E0)[0])
    # twist by 5 torsion for LW case (b)
    case_b = False
    if 5 in isoprimes or True:
        try:
            t5 = int(pari.elltors(pari.ellinit(pari.elltwist(E0, 5)))[0])
            n5 = sum(1 for row in M[0:1] for d in row if d > 1 and val(d, 5) == 5 and d % 5 == 0)
            case_b = (t5 % 5 == 0) and (5 in isoprimes) and n5 == 1
        except Exception:
            case_b = False
    cmfield = cmd
    # numeric inputs
    v = inp.ver.get(c + "1")
    vrow = v if (v and v["status"] == "ok") else None
    sha_round = None
    if vrow:
        try:
            if vrow["sha_is_square"] == "1" and float(vrow["sha_err"]) < 1e-6 and \
                    int(vrow["sha_round"]) > 0:
                sha_round = int(vrow["sha_round"])
        except Exception:
            sha_round = None
    # same curve (repair R-SAME): the descent row, the period row and the L-value row must all be the
    # minimal model of Cremona curve 1 of the class; otherwise nothing of that row is used
    Emin = [int(E0[i]) for i in range(5)]
    ninf_E = 2 if int(pari.sign(E0.disc())) > 0 else 1
    s = inp.sel.get(c)
    sel_ok, curve_note = False, ""
    if s and s["status"] == "certified":
        try:
            Es = pari.ellinit(pari.ellminimalmodel(pari.ellinit(ast.literal_eval(s["ainvs"]))))
            sel_ok = (lbr["curve"] == c + "1" and s["curve"] == c + "1" and
                      [int(Es[i]) for i in range(5)] == Emin and int(s["ninf"]) == ninf_E)
        except Exception:
            sel_ok = False
        if not sel_ok:
            curve_note = "curve_mismatch: descent row is not the minimal model of curve 1"
    per0 = inp.per.get(c)
    per_ok = bool(per0 and per0.get("ainvs_min") == str(Emin).replace(" ", ""))
    x, xsrc = None, ""
    if r == 0:
        if sel_ok and s["n0"] and s["den"] and int(s["n0"]) != 0:
            x, xsrc = Fraction(int(s["n0"]), int(s["den"])), "sel10k"
        elif sha_round:
            x, xsrc = Fraction(sha_round * cprod, T0 * T0), "bsd_verification"
    xiv = x_interval_check(pari, E0, N, lbr, x) if (r == 0 and x is not None) else ""
    per = inp.per.get(c)
    xcert = bool(r == 0 and x is not None and x != 0 and xsrc == "sel10k" and sel_ok and per_ok and per
                 and per.get("pin") == "pinned")
    pernote = (("period:" + per["pin"]) if (per and r == 0) else "") + (("; " + curve_note) if curve_note else "")
    return dict(E0=E0, N=N, r=r, w=w, cm=cmfield, fa=fa, typ=typ, red=red, tam=tam, vdisc=vdisc,
                cprod=cprod, M=M, isoprimes=isoprimes, tors_cls_primes=tors_cls_primes, T0=T0,
                case_b=case_b, sha_round=sha_round, x=x, xsrc=xsrc, xiv=xiv, ncurves=ncurves,
                xcert=xcert, pernote=pernote, ixc=inp.ix.get(c), c10=inp.c10.get(c),
                ainvs=ainvs, sel_ok=sel_ok, sel_g=(int(s["g"]) if sel_ok and s.get("g") else 0),
                curve1=(lbr["curve"] == c + "1"))


def x_interval_check(pari, E0, N, lbr, x):
    """interval for L(E0,1)/Omega from the certified Lambda(1) interval and PARI periods at two
    precisions; reports whether the rational x lies inside. Not a certificate for the period
    (no a priori error theorem for the AGM in PARI): input M1 stays unresolved."""
    try:
        outs = []
        av = [int(E0[i]) if False else E0[i] for i in range(5)]
        for digits in (80, 120):
            pari.set_real_precision(digits)
            Ek = pari.ellinit(av)
            comps = 2 if pari.sign(Ek.disc()) > 0 else 1
            outs.append(Ek.omega()[0] * comps)
        pari.set_real_precision(38)
        om1, om2 = outs
        delta = 4 * abs(om1 - om2) + abs(om2) * pari("2^-250")
        lo, hi = pari(lbr["lo"]), pari(lbr["hi"])
        eps = pari("2^-250")
        fac = 2 * pari.Pi() / pari.sqrt(N)
        Llo, Lhi = lo * fac * (1 - eps), hi * fac * (1 + eps)
        xlo, xhi = Llo / (om2 + delta), Lhi / (om2 - delta)
        xf = pari(x.numerator) / pari(x.denominator)
        inside = bool(xlo <= xf <= xhi)
        width = float((xhi - xlo) / abs(xf)) if xf != 0 else float(xhi - xlo)
        return "in" if inside else "OUT", width
    except Exception as e:
        return "err:" + str(e)[:40], 0.0


# ---------------------------------------------------------------- p-level data
def frob_irreducible(I, p):
    key = ("_frob", p)
    if key not in I:
        found = False
        for l in range(2, 400):
            if l == p or I["N"] % l == 0 or primes_of(l) != {l}:
                continue
            al = I["_ap"](l)
            t = (al * al - 4 * l) % p
            if t != 0 and pow(t, (p - 1) // 2, p) == p - 1:
                found = True
                break
        I[key] = found
    return I[key]


def pdata(I, p):
    d = {}
    fa = I["fa"]
    if p in fa:
        d["red"] = {"add": "additive", "split": "mult_split", "nonsplit": "mult_nonsplit"}[I["red"][p]]
        d["ap"] = ""
        d["ord"] = ""
    else:
        ap = I["_ap"](p)
        d["red"] = "good"
        d["ap"] = ap
        d["ord"] = 1 if ap % p != 0 else 0
    d["irr"] = 0 if p in I["isoprimes"] else 1
    if p in MAZUR_PRIMES and p > 2 and d["irr"]:
        # irr(p) = 1 only with a Frobenius certificate: a prime l not dividing pN with a_l^2 - 4l a
        # non-square mod p (then the characteristic polynomial of Frob_l has no root in F_p)
        if not frob_irreducible(I, p):
            d["irr"] = 0
    d["tors"] = 1 if p in I["tors_cls_primes"] else 0
    ram = 0
    for q in fa:
        if q != p and val(I["N"], q) == 1 and I["vdisc"][q] % p != 0:
            ram = 1
    d["ram"] = ram
    d["surj"] = 1 if (I["typ"] == "S" and p >= 11 and p not in fa) else 0
    return d


def vcheck(I, p):
    """v_an = ord_p S_an(E0), exact bookkeeping from x for r = 0; numeric from bsd_verification
    for r = 1; also cross-check."""
    vs = None
    if I["sha_round"]:
        vs = val(I["sha_round"], p)
    vx = None
    if I["r"] == 0 and I["x"] is not None:
        vx = fval(I["x"], p) + 2 * val(I["T0"], p) - val(I["cprod"], p)
    return vx, vs


def decide(I, hgrow, p, d):
    """returns dict(rule, status, gaps, ub, ub_rule, code, note, v_an, hyp, level)"""
    typ, r = I["typ"], I["r"]
    fa = I["fa"]
    out = dict(rule="", status="exception", gaps=[], ub="", ub_rule="", code="", note="", hyp="")
    vx, vs = vcheck(I, p)
    v_an = vx if vx is not None else vs
    out["v_an"] = "" if v_an is None else v_an
    mism = vx is not None and vs is not None and vx != vs
    # ---- p = 2: only rule P2r0 (rank 0, exact descent, ord_2 S_an = 0); everything else is E-P2
    if p == 2:
        c = I["cls"]
        row = I["p2"].get(c)
        sr = I.get("satrow")
        if I["r"] == 1 and sr is not None:
            ok = (sr["sat_cert"] == "1" and sr["p2_rule"] == "P2r1" and I["sel_ok"] and I["curve1"] and I["w"] == -1
                  and I["sel_s"] == "0" and sr["ord2_San"] == "0" and sr["theta_excl"] == "1")
            if sr["p2_rule"] == "anomaly":
                out.update(code="anomaly", level="open", note="2-part rank 1: " + sr["p2_why"])
            elif ok:
                g = ["R1CLEM", "TH0", "P1", "C5"] + (["C5A"] if I["disc_neg"] else [])
                out.update(rule="P2r1", status="conditional", gaps=g,
                           hyp="r=1, saturation+height certified (s16_sat), k and j pinned, r2=1, s=0, ord_2 S_an=0")
            else:
                out.update(code="E-P2", level="open", note="2-part rank 1: " + (sr["p2_why"] or sr["sat_fail"] or
                           ("pending" if sr["p2_rule"] == "pending" else "not P2r1")))
            return out
        if row is None:
            out.update(code="E-INPUT" if not I["p2_present"] else "E-P2", level="open",
                       note="2-part: p2_r0.csv missing" if not I["p2_present"]
                       else "2-part: reason=nodescent (class not in p2_r0.csv)")
        elif row["rule"] == "P2r0e":
            out.update(rule="P2r0e", status="conditional", gaps=list(GAPS["P2r0e"]),
                       hyp="r=0, pinned period, r2=0, s>0 (Cassels pairing, flag CASSELS), ord_2 S_an=s")
        elif row["rule"] == "P2r0":
            out.update(rule="P2r0", status="conditional", gaps=list(GAPS["P2r0"]),
                       hyp="r=0, pinned period, 2-Selmer bound 0 beyond torsion, ord_2 S_an=0")
        else:
            out.update(code="E-P2", level="open", note="2-part: reason=" + row["reason"])
        if mism:
            out["note"] = (out["note"] + "; " if out["note"] else "") + f"info: ord_2 from x={vx}, numeric sha={vs}"
        return out
    if mism:
        out.update(code="anomaly", note=f"v_an from x={vx} differs from numeric sha={vs}", level="open")
        return out
    red = d["red"]
    # ---- CM classes
    if typ == "CM":
        D = I["cm"]
        kr = I["_kron"](D, p)
        if r == 0:
            if p == 3:
                if D in (-3, -12, -27):
                    out.update(code="E-CM", note=f"CM field Q(sqrt-3), disc {D}", level="open")
                else:
                    g = list(GAPS["CM0_bad"]) if (p in fa or kr == 0) else []
                    out.update(rule="CM0-3", status="closed" if not g else "conditional", gaps=g,
                               hyp="r=0,p=3,CM field != Q(sqrt-3)")
                return out
            if p >= 5:
                g = list(GAPS["CM0_bad"]) if (p in fa or kr == 0) else []
                out.update(rule="CM0", status="closed" if not g else "conditional", gaps=g,
                           hyp="r=0,p>=5")
                return out
        else:
            if kr == 1 and p > 2:
                g = GAPS["CM1s_good"] if p not in fa else GAPS["CM1s_bad"]
                out.update(rule="CM1s", status="closed" if not g else "conditional", gaps=list(g),
                           hyp="r=1,p odd split in CM field")
                return out
        # remaining CM pairs: heegner bound (C1 / CM1i)
        return heegner_rule(I, hgrow, p, d, out, v_an, cm=True, kr=kr)
    # ---- tier A (no numerical input)
    cands = []
    good_or_mult = red in ("good", "mult_split", "mult_nonsplit")
    ordinary = (red != "good") or d["ord"] == 1
    if r == 0 and p >= 3 and good_or_mult and ordinary and d["irr"] and d["ram"]:
        cands.append(("A1", GAPS["A1"], "r=0,p>=3,good ord/mult,irr,ram"))
    if r <= 1 and typ == "S" and p > 2 and p not in fa and d["ap"] != "" and d["ap"] % p == 0 and \
            (p != 3 or d["ap"] == 0):
        cands.append(("A2", GAPS["A2"], "semistable,p|a_p"))
    if r == 1 and p not in fa and p > 2 and d["ap"] != "" and d["ap"] % p != 0 and d["irr"] and d["ram"]:
        cands.append(("A3", GAPS["A3"], "r=1,p∤2Na_p,irr,ram"))
    if r == 1 and typ == "S" and p >= 3 and p not in fa and d["ap"] != "" and d["ap"] % p != 0 and d["irr"]:
        cands.append(("A4", GAPS["A4"], "r=1,semistable,p∤N a_p,irr"))
    if cands:
        cands.sort(key=lambda t: len(t[1]))
        ids = [t[0] for t in cands]
        # A3 and A4 together are written A4|A3
        rule = "|".join(sorted(ids, key=lambda s: -ord(s[1]))) if len(ids) > 1 else ids[0]
        best = cands[0]
        # type S, r = 0: a pair whose only closing rule is a preprint-based one (A2) goes through B2
        # (JSW 7.2.1(i), p. 422: odd p of good or multiplicative reduction, irr(p), L(E,1) != 0) when its
        # hypotheses hold; A2 stays as the fallback
        ub_b2 = (fval(I["x"], p) - val(I["cprod"], p)) if I["x"] is not None else None
        if ub_b2 is not None and r == 0 and v_an != "" and ub_b2 != v_an - 2 * val(I["T0"], p):
            out.update(code="anomaly", note=f"ub={ub_b2} differs from v_an - 2 ord_p #T = {v_an - 2 * val(I['T0'], p)}",
                       level="open")
            return out
        if (r == 0 and typ == "S" and "PREPRINT" in best[1] and p >= 3 and good_or_mult and d["irr"]
                and I["x"] is not None and v_an == 0 and ub_b2 == 0):
            ub = ub_b2
            out["ub"], out["ub_rule"] = ub, "B2"
            gaps = drop_cert(GAPS["B2"], I["xcert"])
            out.update(rule="B2", status="closed" if not gaps else "conditional", gaps=list(gaps),
                       hyp="r=0,p odd,good/mult,irr; v_an=0" + ("; x certified" if I["xcert"] else "")
                       + "; type S, B2 instead of A2")
            return out
        out.update(rule=rule, status="closed" if not best[1] else "conditional", gaps=list(best[1]),
                   hyp=best[2])
        return out
    # ---- tier B, r = 0
    if r == 0:
        if p >= 3 and good_or_mult and d["irr"]:
            if I["x"] is None:
                out.update(code="E-INPUT", note="x=L/Omega unavailable (sel10k and bsd_verification)", level="open")
                return out
            ub = fval(I["x"], p) - val(I["cprod"], p)
            out["ub"], out["ub_rule"] = ub, "B2"
            gaps = drop_cert(GAPS["B2"], I["xcert"])
            if v_an < 0 or v_an % 2 == 1:
                out.update(code="anomaly", note=f"v_an={v_an} negative or odd", level="open")
            elif ub != v_an - 2 * val(I["T0"], p):
                out.update(code="anomaly", note=f"ub={ub} differs from v_an - 2 ord_p #T = {v_an - 2 * val(I['T0'], p)}",
                           level="open")
            elif v_an == 0 and ub == 0:
                out.update(rule="B2", status="closed" if not gaps else "conditional", gaps=list(gaps),
                           hyp="r=0,p odd,good/mult,irr; v_an=0" + ("; x certified" if I["xcert"] else ""))
            else:
                out.update(code="E-LB", note=f"v_an={v_an}>=2, ub=v_an, no lower bound", level="open")
            return out
        # residual r = 0 codes
        if red == "additive" and I["c10"] and p >= 3:
            I["_ix_list"] = I["c10"]
            return heegner_rule(I, None, p, d, out, v_an, cm=False, kr=0, c10=True)
        if red == "additive":
            out.update(code="E-ADD0", note="r=0, odd additive p: no certified C1-0 index (" + (I["pernote"] or "no period row") + ")", level="open")
        elif p == 3 and red == "good" and d["ord"] == 0 and abs(d["ap"]) == 3:
            out.update(code="E-SS3", note="p=3 supersingular a_3=+-3, E[3] reducible", level="open")
        elif d["tors"]:
            out.update(code="E-TORS", note="rational p-torsion in class", level="open")
        elif not d["irr"]:
            out.update(code="E-REDUC", note="E[p] reducible, no rational torsion, no rule", level="open")
        else:
            out.update(code="E-INPUT", note="no rule applies", level="open")
        return out
    # ---- r = 1: tier C
    return heegner_rule(I, hgrow, p, d, out, v_an, cm=False, kr=0)


def heegner_ok(I, D):
    """hypotheses (G3) of Lemma GZ1 on the discriminant: D < -4 fundamental (hence D = 1 mod 4 here),
    gcd(D, 2N) = 1 and every prime dividing N split in Q(sqrt D)"""
    if D > -7 or not I["_isfund"](D) or math.gcd(D, 2 * I["N"]) != 1:
        return False
    return all(I["_kron"](D, q) == 1 for q in I["fa"])


def gz1_valuation(I, p, D, Iv, q1):
    """ord_p S_an(E0) = 2 ord_p k + 2 ord_p #T - ord_p q_1 - ord_p prod c_q (Lemma GZ1(g), p odd), k = Iv the
    pinned 2|m|, q_1 = j/g pinned. Returns None unless every hypothesis (G1)-(G4) is checked:
    E0 = curve 1 (lbcert row and descent row), w = -1 and certified L'(E0,1) != 0 (lbcert, j = 1), D as in
    heegner_ok, certified L(E0^D,1) != 0 (a pinned row of s15_index.py has j_D = 0), p odd, p not dividing D
    and p not dividing #T."""
    if q1 is None or p == 2 or not I["curve1"] or not I["sel_ok"] or q1[1] != I["sel_g"]:
        return None
    if I["r"] != 1 or I["w"] != -1 or D % p == 0 or I["T0"] % p == 0 or not heegner_ok(I, D):
        return None
    return 2 * val(Iv, p) + 2 * val(I["T0"], p) - fval(Fraction(q1[0], q1[1]), p) - val(I["cprod"], p)


def heegner_rule(I, hgrow, p, d, out, v_an, cm, kr, c10=False):
    r, red = I["r"], d["red"]
    if p == 2:
        out.update(code="E-P2", level="open")
        return out
    if r == 0 and not c10:
        # a rank 0 class never uses J_D except through C1-0 (gap C10); Lemma GZ1 does not cover it
        out.update(code="E-INPUT", note="rank 0 without a C1-0 index: no rule", level="open")
        return out
    if d["tors"]:
        out.update(code="E-TORS", note="rational p-torsion in class (LW case (a)/tors(p)=1)", level="open")
        return out
    if p == 5 and I["case_b"]:
        out.update(code="E-TORS", note="LW Theorem 1 case (b)", level="open")
        return out
    cert = I["c10"] if c10 else I["ixc"]            # [(D, I, sat_below, sat_index, q1)] pinned intervals; ub = ord_p J_D = 2 ord_p I
    if hgrow is None and not cert:
        out.update(code="E-INPUT", note="no certified index (data/s15_inputs) and Heegner index row missing", level="open")
        return out
    best, src, bestq = None, "", None
    gzv = set()
    if cert:
        for D, Iv, sb, si, q1 in cert:
            if D % p != 0 and Iv > 0:
                o = 2 * val(Iv, p)
                if best is None or o < best:
                    best, bestq = o, (D, Iv, q1)
                if not c10:
                    g_ = gz1_valuation(I, p, D, Iv, q1)
                    if g_ is not None:
                        gzv.add(g_)
        src = "interval index"
    if best is None and hgrow is not None and not c10:
        try:
            tried = ast.literal_eval(hgrow["tried_D_I"])
        except Exception:
            tried = []
        for D, Iv in tried:
            if int(D) % p != 0 and int(Iv) > 0:
                o = 2 * val(int(Iv), p)
                best = o if best is None else min(best, o)
        src = "floating-point Heegner index"
    if best is None:
        out.update(code="E-INPUT", note="no discriminant D with p not dividing D and a certified index", level="open")
        return out
    ub = best
    ubp = 2 * (ub // 2)
    rule = "CM1i" if (cm and kr == -1 and p >= 5 and red == "good") else ("C10" if c10 else "C1")
    certified = src == "interval index"
    # rank 1: v_an from Lemma GZ1(g) with the pinned k and the pinned q_1 (never from the numeric sha_round);
    # the value must be the same for every discriminant with a pinned q_1 (S_an does not depend on D)
    q1ok = False
    if not c10 and r == 1 and certified:
        if len(gzv) > 1:
            out.update(code="anomaly", note=f"GZ1 valuations differ between discriminants: {sorted(gzv)}", level="open")
            return out
        if gzv:
            q1ok = True
            gz = next(iter(gzv))
            if v_an != "" and v_an is not None and v_an != gz:
                out.update(code="anomaly", note=f"v_an={gz} from GZ1, numeric sha gives {v_an}", level="open")
                return out
            v_an = gz
            out["v_an"] = gz
    if v_an == "" or v_an is None:
        out.update(code="E-INPUT", note="v_an unavailable (no bsd_verification row, q_1 not pinned)", level="open")
        return out
    def gaplist(key):
        g = list(GAPS[key])
        g = drop_cert(g, certified)
        # M4 and M4s stay on every row that reads a pinned k: a pinned k identifies Q_D only for a generator
        # (Remark 3 of Lemma GZ1), and the height window rests on M4s
        if r == 1 and not c10 and not q1ok:
            g.append("Q1PIN")
        if r == 1 and not c10 and q1ok and I.get("satcls"):
            g = sat_gaps(g, I["disc_neg"])
        if c10:
            assert "C10" in g and "GZ1" not in g
        return g
    out["ub"], out["ub_rule"] = ub, rule
    if v_an < 0 or v_an % 2 == 1 or v_an > ubp:
        out.update(code="anomaly", note=f"v_an={v_an}, ub={ub}", level="open")
    elif v_an == 0 and ubp == 0:
        g = gaplist("CM1i" if rule == "CM1i" else ("C10" if rule == "C10" else "C1"))
        out.update(rule=rule, status="closed" if not g else "conditional", gaps=g,
                   hyp="p∤D, tors(p)=0, ub'=v_an=0; index source: " + src +
                   ("; v_an from GZ1 (k, q_1 pinned)" if q1ok else ""))
    elif v_an == 0:
        out.update(code="E-IDX", note=f"ord_p J_D={ub}>0 for every D tried, v_an=0", level="open")
    else:
        out.update(code="E-LB", note=f"v_an={v_an}>=2, ub={ub}", level="open")
    return out


# ---------------------------------------------------------------- class-level
def prime_set(I, hgrow):
    typ, r, N = I["typ"], I["r"], I["N"]
    P = set(I["fa"]) | {2}
    nonirr = set(I["isoprimes"])
    shap = primes_of(I["sha_round"]) if I["sha_round"] else set()
    xp = set()
    if I["x"] is not None:
        xp = primes_of(I["x"].numerator) | primes_of(I["x"].denominator)
    extra = nonirr | shap | primes_of(I["cprod"]) | I["tors_cls_primes"]
    D, J = set(), set()
    if hgrow:
        try:
            for Dv, Iv in ast.literal_eval(hgrow["tried_D_I"]):
                D |= primes_of(Dv) if abs(int(Dv)) > 1 else set()
                if int(Iv) > 1:
                    J |= primes_of(Iv)
        except Exception:
            pass
    for lst in (I.get("ixc"), I.get("c10")):
        for Dv, Iv, _sb, _si, q1 in (lst or []):
            D |= primes_of(Dv) if abs(int(Dv)) > 1 else set()
            if int(Iv) > 1:
                J |= primes_of(Iv)
            if q1:
                J |= primes_of(q1[0]) | primes_of(q1[1])
    s_b2 = bool(typ == "S" and r == 0 and I["xcert"])      # type S, r = 0, pinned x: generic rule B2
    if typ == "S" and not s_b2:
        P |= {3, 5, 7}
    elif typ == "NS" or s_b2:
        P |= {3} if r == 0 else set()
        P |= extra | xp
        if r == 1:
            P |= D | J
    else:  # CM
        P |= {3}
        if r == 1:
            P |= primes_of(I["cm"]) | J | shap
        else:
            P |= set()
    if typ == "S":
        P |= shap
    return sorted(P)


def flag_str(d, I, p):
    return ";".join(f"{k}={v}" for k, v in [
        ("red", d["red"]), ("ap", d["ap"]), ("ord", d["ord"]), ("irr", d["irr"]), ("tors", d["tors"]),
        ("ram", d["ram"]), ("surj", d["surj"]), ("semi", int(I["typ"] == "S")),
        ("cm", I["cm"]), ("cp", I["tam"].get(p, 1)), ("T", I["T0"])])


COV_COLS = ["class", "N", "r", "p", "type", "flags", "v_an", "ub", "ub_rule", "rule", "hyp", "status",
            "gaps", "sec", "code", "note"]
EXC_COLS = ["class", "N", "r", "p", "curves", "type", "red_p", "ap", "irr", "tors", "ram", "surj", "v_an",
            "ub", "ub_rule", "code", "level", "obstruction"]
GEN_COLS = ["class", "N", "r", "type", "P_C", "generic_rule", "gaps", "inputs", "generic_status", "class_status"]


def generic_row(I, hgrow, P):
    typ, r = I["typ"], I["r"]
    if hgrow is None and I.get("ixc"):
        hgrow = {"tried_D_I": "[]"}
    cg = lambda key: drop_cert(GAPS[key], I.get("xcert") if key == "B2" else I.get("ixc"))
    if typ == "S":
        rule = "SU2a|JSW121|BSTW15" if r == 0 else "JSW121|BSTW15"
        if r == 0:
            if I["xcert"]:
                g = cg("B2")
                return "B2", g, "", "closed" if not g else "conditional"
            rule = "SU2a|BSTW15"
        return rule, ["PREPRINT"], "", "conditional"
    if typ == "CM":
        if r == 0:
            return "CM0", [], "", "closed"
        if hgrow is None:
            return "CM1s|CM1i", [], "Heegner index row missing", "E-INPUT"
        return "CM1s|CM1i", cg("CM1i"), "", "conditional"
    if r == 0:
        if I["x"] is None:
            return "B2", GAPS["B2"], "x unavailable", "E-INPUT"
        g = cg("B2")
        return "B2", g, "", "closed" if not g else "conditional"
    if hgrow is None:
        return "C1", GAPS["C1"], "Heegner index row missing (J_D, x_D)", "E-INPUT"
    g = cg("C1")
    if not any(t[4] for t in (I.get("ixc") or [])):
        g.append("Q1PIN")
    elif I.get("satcls"):
        g = sat_gaps(g, I["disc_neg"])
    return "C1", g, "", "conditional"


def class_status_of(pairs, generic_status):
    """closed iff the generic rule and every pair row are closed; exception if one of them is an
    exception or a missing input; conditional otherwise"""
    sts = {r["status"] for r in pairs} | {generic_status}
    if not pairs or not sts <= {"closed", "conditional"}:
        return "exception"
    return "conditional" if "conditional" in sts else "closed"


def run_class(pari, c, inp):
    lbr = inp.lb[c]
    I = invariants(pari, c, lbr, inp)
    I["cls"], I["p2"], I["p2_present"] = c, inp.p2, inp.p2_present
    I["disc_neg"] = int(pari.sign(I["E0"].disc())) < 0
    I["satrow"] = inp.sat.get(c)
    I["sel_s"] = (inp.sel.get(c) or {}).get("s", "")
    I["satcls"] = False
    if c in inp.satD and I["sel_ok"] and I["sel_g"] and I["curve1"] and I["r"] == 1:
        I["ixc"] = [(D, k, sb, si, (j, I["sel_g"])) for D, k, sb, si, j in inp.ixsat[c]]
        I["satcls"] = True
    E0 = I["E0"]
    cache = {}
    def ap(p):
        if p not in cache:
            cache[p] = int(pari.ellap(E0, p))
        return cache[p]
    I["_ap"] = ap
    I["_kron"] = lambda D, p: int(pari.kronecker(D, p))
    I["_isfund"] = lambda D: bool(int(pari.isfundamental(D)))
    hg = inp.hg.get(c + "1")
    P = prime_set(I, hg)
    cov, exc = [], []
    curves_label = ",".join(f"{c}{k + 1}" for k in range(I["ncurves"]))
    for p in P:
        d = pdata(I, p)
        o = decide(I, hg, p, d)
        st_, g_, used_ = accept_gaps(o["status"], o["rule"], o["gaps"], inp.accepted) if not o["code"] \
            else (o["status"], o["gaps"], [])
        if used_:
            o["status"], o["gaps"] = st_, g_
            o["note"] = (o["note"] + "; " if o["note"] else "") + "accepted gaps: " + "+".join(used_)
        row = {"class": c, "N": I["N"], "r": I["r"], "p": p, "type": I["typ"], "flags": flag_str(d, I, p),
               "v_an": o.get("v_an", ""), "ub": o["ub"], "ub_rule": o["ub_rule"], "rule": o["rule"],
               "hyp": o["hyp"], "status": o["status"] if not o["code"] else "exception",
               "gaps": "+".join(o["gaps"]), "code": o["code"], "note": o["note"],
               "sec": ("M5a" if (not o["code"] and d["irr"] and
                                 any(x in SEC_RULES for x in o["rule"].split("|"))) else "")}
        cov.append(row)
        if row["status"] != "closed":
            level = o.get("level", "numeric" if o["status"] == "conditional" else "open")
            obstruction = o["note"] if o["code"] else "rule " + o["rule"] + " applies; unresolved: " + row["gaps"]
            exc.append({"class": c, "N": I["N"], "r": I["r"], "p": p, "curves": curves_label,
                        "type": I["typ"], "red_p": d["red"], "ap": d["ap"], "irr": d["irr"],
                        "tors": d["tors"], "ram": d["ram"], "surj": d["surj"], "v_an": row["v_an"],
                        "ub": o["ub"], "ub_rule": o["ub_rule"], "code": o["code"] or "conditional",
                        "level": level, "obstruction": obstruction})
    grule, ggaps, ginp, gstat = generic_row(I, hg, P)
    st_, g_, used_ = accept_gaps(gstat, grule, ggaps, inp.accepted)
    if used_:
        gstat, ggaps, ginp = st_, g_, (ginp + "; " if ginp else "") + "accepted gaps: " + "+".join(used_)
    xnote = I["xiv"]
    gen = {"class": c, "N": I["N"], "r": I["r"], "type": I["typ"], "P_C": " ".join(map(str, P)),
           "generic_rule": grule, "gaps": "+".join(ggaps),
           "inputs": (ginp + ("; x_iv=" + str(xnote) if xnote else "") + ("; " + I["pernote"] if I["pernote"] else "")
                      + ("; index:cert" if I["ixc"] else "")).strip("; "), "generic_status": gstat}
    gen["class_status"] = class_status_of(cov, gstat)
    return cov, exc, gen


class Timeout(Exception):
    pass


def _alarm(signum, frame):
    raise Timeout()


def writer_open(path):
    exist = os.path.exists(path + ".part")
    f = open(path + ".part", "a", newline="")
    return f, exist


def shard_main(a):
    out = a.out
    os.makedirs(out, exist_ok=True)
    inp = Inputs(a.inputs_dir)
    ok, unc = scope(inp)
    mine = [c for c in ok if int(inp.lb[c]["conductor"]) % a.nshards == a.shard]
    if a.only:
        mine = [c for c in mine if c in set(a.only.split(","))]
    if a.limit:
        mine = mine[:a.limit]
    k = a.shard
    paths = {n: os.path.join(out, f"{n}_{k}.csv") for n in ("coverage", "exceptions", "generic")}
    if a.redo:
        # rebuild from the current inputs: old part files are dropped, the final files are replaced
        # only by the rename at the end of the run
        for p in paths.values():
            if os.path.exists(p + ".part"):
                os.remove(p + ".part")
    elif all(os.path.exists(p) for p in paths.values()) and not a.limit and not a.only:
        print("already complete", flush=True)
        return
    done = set()
    gp = paths["generic"] + ".part"
    if os.path.exists(gp):
        done = {r["class"] for r in read_csv(gp)}
        # drop trailing coverage/exception rows of a class cut off before its generic row
        for n, cols in (("coverage", COV_COLS), ("exceptions", EXC_COLS)):
            rows = [r for r in read_csv(paths[n] + ".part") if r["class"] in done]
            with open(paths[n] + ".part", "w", newline="") as f:
                w = csv.DictWriter(f, cols)
                w.writeheader()
                w.writerows(rows)
    fs, ws = {}, {}
    for n, cols in (("coverage", COV_COLS), ("exceptions", EXC_COLS), ("generic", GEN_COLS)):
        f, exist = writer_open(paths[n])
        fs[n] = f
        ws[n] = csv.DictWriter(f, cols)
        if not exist or os.path.getsize(paths[n] + ".part") == 0:
            ws[n].writeheader()
    pari = pari_ctx()
    signal.signal(signal.SIGALRM, _alarm)
    t0, n = time.time(), 0
    todo = [c for c in mine if c not in done]
    print(f"shard {k}: {len(mine)} classes, {len(done)} done, {len(todo)} to do", flush=True)
    for c in todo:
        try:
            signal.alarm(PER_CLASS_SECONDS)
            cov, exc, gen = run_class(pari, c, inp)
            signal.alarm(0)
        except BaseException as e:
            signal.alarm(0)
            if isinstance(e, KeyboardInterrupt):
                raise
            msg = ("timeout" if isinstance(e, Timeout) else type(e).__name__ + ": " + str(e))[:120].replace("\n", " ")
            N = int(inp.lb[c]["conductor"])
            r = int(inp.lb[c]["j"])
            cov = [{"class": c, "N": N, "r": r, "p": "", "type": "", "flags": "", "v_an": "", "ub": "",
                    "ub_rule": "", "rule": "", "hyp": "", "status": "exception", "gaps": "", "code": "E-INPUT",
                    "note": "class error: " + msg}]
            exc = [{"class": c, "N": N, "r": r, "p": "", "curves": "", "type": "", "red_p": "", "ap": "",
                    "irr": "", "tors": "", "ram": "", "surj": "", "v_an": "", "ub": "", "ub_rule": "",
                    "code": "E-INPUT", "level": "open", "obstruction": "class error: " + msg}]
            gen = {"class": c, "N": N, "r": r, "type": "", "P_C": "", "generic_rule": "", "gaps": "",
                   "inputs": "class error: " + msg, "generic_status": "E-INPUT",
                   "class_status": "exception"}
        ws["coverage"].writerows(cov)
        ws["exceptions"].writerows(exc)
        ws["generic"].writerow(gen)
        for f in fs.values():
            f.flush()
        n += 1
        if n % 250 == 0:
            print(f"shard {k}: {n}/{len(todo)} classes, {time.time() - t0:.0f}s", flush=True)
    for f in fs.values():
        f.close()
    if a.limit or a.only:
        print(f"test run: {n} classes, {time.time() - t0:.1f}s; part files kept in {out}")
        return
    # uncertified classes of this shard: listed in generic with status rank_uncertified
    with open(gp, "a", newline="") as f:
        w = csv.DictWriter(f, GEN_COLS)
        for c in unc:
            if int(inp.lb[c]["conductor"]) % a.nshards == k:
                N = int(inp.lb[c]["conductor"])
                w.writerow({"class": c, "N": N, "r": "", "type": "", "P_C": "", "generic_rule": "",
                            "gaps": "", "inputs": "no interval certificate for j in {0,1}",
                            "generic_status": "rank_uncertified",
                            "class_status": "exception"})
    for n_, p in paths.items():
        with open(p + ".part", "a") as f:
            f.write(f"#complete {NMIN} {NMAX}\n")
        os.rename(p + ".part", p)
    print(f"shard {k} complete: {n} classes, {time.time() - t0:.0f}s", flush=True)


def merge_main(a):
    out = a.out
    import collections
    for n, cols in (("exceptions", EXC_COLS), ("generic", GEN_COLS)):
        rows = []
        for k in range(a.nshards):
            p = os.path.join(out, f"{n}_{k}.csv")
            if not os.path.exists(p):
                sys.exit(f"missing {p}")
            rows += read_csv(p)
        rows.sort(key=lambda r: (class_key(r["class"]), int(r.get("p") or 0)))
        with open(os.path.join(out, n + f".csv.{os.getpid()}.part"), "w", newline="") as f:
            w = csv.DictWriter(f, cols)
            w.writeheader()
            w.writerows(rows)
            f.write(f"#complete {NMIN} {NMAX}\n")
        os.rename(os.path.join(out, n + f".csv.{os.getpid()}.part"), os.path.join(out, n + ".csv"))
        if n == "exceptions":
            print("exceptions rows:", len(rows))
            print("by code :", dict(collections.Counter(r["code"] for r in rows)))
            print("by level:", dict(collections.Counter(r["level"] for r in rows)))
    cov = []
    for k in range(a.nshards):
        cov += read_csv(os.path.join(out, f"coverage_{k}.csv"))
    print("pairs:", len(cov))
    print("by status:", dict(collections.Counter(r["status"] for r in cov)))
    print("by rule  :", dict(collections.Counter(r["rule"] for r in cov if r["rule"])))
    g = collections.Counter()
    for r in cov:
        for x in r["gaps"].split("+"):
            if x:
                g[x] += 1
    print("pairs touching each unresolved GAP:", dict(g))
    gen = read_csv(os.path.join(out, "generic.csv"))
    print("generic status:", dict(collections.Counter(r["generic_status"] for r in gen)))
    print("class status  :", dict(collections.Counter(r["class_status"] for r in gen)))
    print("closed classes:", sum(1 for r in gen if r["class_status"] == "closed"))


if __name__ == "__main__":
    _start = os.getcwd()
    if not os.path.isdir("bsd-research") and os.path.isdir("data/lbcert"):
        os.chdir("..")          # started with the repository folder as cwd
    ap = argparse.ArgumentParser()
    ap.add_argument("--if-complete", action="store_true")
    ap.add_argument("--shard", type=int)
    ap.add_argument("--nshards", type=int, default=4)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--only", default="", help="comma separated class labels (tests only)")
    ap.add_argument("--out", default="bsd-research/data/s15")
    ap.add_argument("--inputs-dir", default="bsd-research/data/s15_inputs",
                    help="folder of p2_r0.csv and accepted_gaps.txt (tests only)")
    ap.add_argument("--redo", action="store_true",
                    help="recompute a shard whose final files exist (replaced by rename at the end)")
    ap.add_argument("--merge", action="store_true")
    a = ap.parse_args()
    if os.getcwd() != _start and not os.path.isabs(a.out) and a.out != "bsd-research/data/s15":
        # --out was given relative to the folder the script was started from
        a.out = os.path.relpath(os.path.join(_start, a.out), os.getcwd())
    if a.merge:
        if a.if_complete and not all(os.path.exists(os.path.join(a.out, f"{n}_{k}.csv"))
                                     for n in ("coverage", "exceptions", "generic")
                                     for k in range(a.nshards)):
            print("shards not all complete; merge skipped")
        else:
            merge_main(a)
    elif a.shard is not None:
        shard_main(a)
    else:
        ap.error("--shard K or --merge")
