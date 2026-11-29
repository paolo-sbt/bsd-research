#!/usr/bin/env python3
"""analyse.py -- independent re-check and summary of the output of d2_test.gp.

Reads data/s16_b_d/out_*.txt (run from the bsd-research directory), recomputes from the raw
residues (phi values, delta values) the determinants, the statement D1, the ratios Delta, every
quadruple identity of D2 and the solvability of the multiplicative model, compares with the
flags printed by the GP script, tests the explicit form (constant and lambda(l) given by the
Tate self-pairing, see research/s16/TRACK_B_D.md) on the classes outside the calibration range,
and writes data/s16_b_d/summary.json and items.csv.
"""
import ast, glob, itertools, json, math, os, sys, csv

TAG = os.environ.get("S16_TAG", "")   # optional suffix for the output files (e.g. "_oos")

def parse(line):
    f = line.rstrip("\n").split("|")
    return f

def model_solvable(k, edges, q):
    """edges: list of (i, j, Delta) with Delta in F_q^*; solve log Delta = g + x_i + x_j mod q-1."""
    n = q - 1
    # discrete logs base a primitive root
    for g in range(2, q):
        if len({pow(g, e, q) for e in range(n)}) == n:
            break
    dl = {pow(g, e, q): e for e in range(n)}
    E = [(i, j, dl[D]) for (i, j, D) in edges]
    if not E:
        return True
    adj = {}
    for (i, j, b) in E:
        adj.setdefault(i, []).append((j, b)); adj.setdefault(j, []).append((i, b))
    verts = sorted(adj)
    # connected components
    comps, seen = [], set()
    for v in verts:
        if v in seen: continue
        comp, stack = [], [v]; seen.add(v)
        while stack:
            u = stack.pop(); comp.append(u)
            for (w, _) in adj[u]:
                if w not in seen: seen.add(w); stack.append(w)
        comps.append(comp)
    for gam in range(n):
        ok_all = True
        for comp in comps:
            ok_comp = False
            for x0 in range(n):
                x = {comp[0]: x0}; stack = [comp[0]]; ok = True
                while stack and ok:
                    u = stack.pop()
                    for (w, b) in adj[u]:
                        val = (b - gam - x[u]) % n
                        if w in x:
                            if x[w] != val: ok = False; break
                        else:
                            x[w] = val; stack.append(w)
                if ok: ok_comp = True; break
            if not ok_comp: ok_all = False; break
        if ok_all: return True
    return False

def invariants():
    """(N, class) -> (torsion, Tamagawa product, analytic Sha, number of real components)."""
    inv = {}
    for fn in glob.glob("data/s16_b_d/input_rank2_*.txt"):
        for line in open(fn):
            v = ast.literal_eval(line.strip())
            a1, a2, a3, a4, a6 = v[2]
            b2 = a1 * a1 + 4 * a2; b4 = 2 * a4 + a1 * a3; b6 = a3 * a3 + 4 * a6
            b8 = a1 * a1 * a6 + 4 * a2 * a6 - a1 * a3 * a4 + a2 * a3 * a3 - a4 * a4
            disc = -b2 * b2 * b8 - 8 * b4 ** 3 - 27 * b6 * b6 + 9 * b2 * b4 * b6
            inv[(v[0], v[1])] = (v[3], v[4], v[6], 2 if disc > 0 else 1)
    return inv

CALIB_NMAX = 600   # classes with N < CALIB_NMAX were used to find the explicit form; excluded from its count

def main():
    files = sorted(glob.glob("data/s16_b_d/out_*.txt")) if len(sys.argv) < 2 else sys.argv[1:]
    inv = invariants()
    items, other = [], {}
    curves, ends = set(), []
    for fn in files:
        for line in open(fn):
            if line.startswith("C|"):
                f = parse(line); curves.add((int(f[1]), f[2]))
            elif line.startswith("END|"):
                ends.append(line.strip())
            elif line.startswith("R|"):
                f = parse(line)
                st = f[4]
                if st != "ok":
                    key = st.split(":")[0] if st.startswith(("drop", "skip")) else st
                    if st.startswith(("drop", "skip")): key = st
                    other.setdefault((int(f[3]), key), []).append((int(f[1]), f[2]))
                    continue
                N, cls, q, fl = int(f[1]), f[2], int(f[3]), f[5]
                L = ast.literal_eval(f[6]); PH = ast.literal_eval(f[7]); D0 = ast.literal_eval(f[8])
                pairs = ast.literal_eval(f[9])
                kv = dict(x.split("=", 1) for x in f[10:] if "=" in x)
                items.append(dict(N=N, cls=cls, q=q, fl=fl, L=L, PH=PH, D0=D0, pairs=pairs, kv=kv))
    rows, mism = [], []
    for it in items:
        q, L, PH = it["q"], it["L"], it["PH"]; k = len(L)
        delta, det, Dl = {}, {}, {}
        d1chk = d1fail = 0
        for (i, j, dl, dt) in it["pairs"]:
            i -= 1; j -= 1
            mydet = (PH[i][0] * PH[j][1] - PH[i][1] * PH[j][0]) % q
            if mydet != dt: mism.append((it["N"], it["cls"], q, "det", i, j))
            delta[(i, j)] = dl; det[(i, j)] = mydet
            d1chk += 1
            if (dl == 0) != (mydet == 0): d1fail += 1
            if mydet: Dl[(i, j)] = dl * pow(mydet * mydet, -1, q) % q
        nq = nqf = qrk = qrf = 0; bad = []
        for (a, b, c, d) in itertools.combinations(range(k), 4):
            six = [(a, b), (a, c), (a, d), (b, c), (b, d), (c, d)]
            if any(det[e] == 0 for e in six): continue
            nq += 1
            x = Dl[(a, b)] * Dl[(c, d)] % q; y = Dl[(a, c)] * Dl[(b, d)] % q; z = Dl[(a, d)] * Dl[(b, c)] % q
            if not (x == y == z) or x == 0:
                nqf += 1; bad.append([L[a], L[b], L[c], L[d], x, y, z])
            if x and y and z:
                qrk += 1
                ls = [pow(t, (q - 1) // 2, q) for t in (x, y, z)]
                if not (ls[0] == ls[1] == ls[2]): qrf += 1
        edges = [(i, j, D) for (i, j), D in Dl.items() if D != 0]
        model = model_solvable(k, edges, q)
        d0chk = len(it["D0"]); d0fail = sum(1 for v in it["D0"] if v != 0)
        kv = it["kv"]
        # negative control: the same deltas against the phi-vectors shifted cyclically by one prime
        sdet = {(i, j): (PH[(i + 1) % k][0] * PH[(j + 1) % k][1] - PH[(i + 1) % k][1] * PH[(j + 1) % k][0]) % q
                for (i, j) in det}
        s_d1fail = sum(1 for e in det if (delta[e] == 0) != (sdet[e] == 0))
        sDl = {e: delta[e] * pow(sdet[e] * sdet[e], -1, q) % q for e in det if sdet[e]}
        s_model = model_solvable(k, [(i, j, D) for (i, j), D in sDl.items() if D != 0], q)
        s_nq = s_nqf = 0
        for (a, b, c, d) in itertools.combinations(range(k), 4):
            six = [(a, b), (a, c), (a, d), (b, c), (b, d), (c, d)]
            if any(sdet[e] == 0 for e in six): continue
            s_nq += 1
            x = sDl[(a, b)] * sDl[(c, d)] % q; y = sDl[(a, c)] * sDl[(b, d)] % q; z = sDl[(a, d)] * sDl[(b, c)] % q
            if not (x == y == z) or x == 0: s_nqf += 1
        # explicit form: delta = -(comp/2) * Sha*Tam/tors^2 * prod_i t_i/(n_i/q) * det^2  (mod q)
        echk = efail = 0; ebad = []
        if "ncof" in kv and it["N"] >= CALIB_NMAX:
            t = ast.literal_eval(kv["tate"]); m = ast.literal_eval(kv["ncof"])
            tors, tam, sha, comp = inv[(it["N"], it["cls"])]
            if all(x > 0 for x in t) and tors % q and all(x % q for x in m):
                cst = (-comp * pow(2, -1, q) * sha * tam * pow(tors * tors, -1, q)) % q
                for (i, j), dt in det.items():
                    if dt == 0: continue
                    pred = cst * t[i] * t[j] * pow(m[i] * m[j], -1, q) * dt * dt % q
                    echk += 1
                    if pred != delta[(i, j)]: efail += 1; ebad.append([L[i], L[j], delta[(i, j)], pred])
        for name, val in (("nq", nq), ("nqfail", nqf), ("d0fail", d0fail), ("d1fail", d1fail), ("model", int(model))):
            if int(kv[name]) != val: mism.append((it["N"], it["cls"], q, name, kv[name], val))
        rows.append(dict(N=it["N"], cls=it["cls"], q=q, flags=it["fl"], k=k, primes=" ".join(map(str, L)),
                         pairs=len(it["pairs"]), nonzero_det=len(Dl), d0chk=d0chk, d0fail=d0fail,
                         d1chk=d1chk, d1fail=d1fail, quads=nq, quadfail=nqf, qr_quads=qrk, qr_fail=qrf,
                         model=int(model), log10p=float(kv["lp"].replace(" E", "e")), bad=json.dumps(bad),
                         explicit_chk=echk, explicit_fail=efail, explicit_bad=json.dumps(ebad),
                         scr_d1fail=s_d1fail, scr_model=int(s_model), scr_quads=s_nq, scr_quadfail=s_nqf))
    with open("data/s16_b_d/items%s.csv" % TAG, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    def agg(sel):
        r = [x for x in rows if sel(x)]
        return dict(items=len(r), items_k4_usable=sum(1 for x in r if x["quads"] > 0),
                    pairs=sum(x["pairs"] for x in r), nonzero_det_pairs=sum(x["nonzero_det"] for x in r),
                    d0_checks=sum(x["d0chk"] for x in r), d0_fail=sum(x["d0fail"] for x in r),
                    d1_checks=sum(x["d1chk"] for x in r), d1_fail=sum(x["d1fail"] for x in r),
                    quadruples=sum(x["quads"] for x in r), quad_fail=sum(x["quadfail"] for x in r),
                    items_with_quad_fail=sum(1 for x in r if x["quadfail"] > 0),
                    qr_quadruples=sum(x["qr_quads"] for x in r), qr_fail=sum(x["qr_fail"] for x in r),
                    model_fail=sum(1 for x in r if not x["model"]),
                    explicit_checks=sum(x["explicit_chk"] for x in r), explicit_fail=sum(x["explicit_fail"] for x in r),
                    explicit_log10p=round(-sum(x["explicit_chk"] * math.log10(x["q"]) for x in r), 2),
                    scrambled_control=dict(d1_fail=sum(x["scr_d1fail"] for x in r), quadruples=sum(x["scr_quads"] for x in r),
                                           quad_fail=sum(x["scr_quadfail"] for x in r), model_fail=sum(1 for x in r if not x["scr_model"])),
                    independent_constraints_log10p=round(sum(x["log10p"] for x in r), 3))
    qs = sorted({x["q"] for x in rows})
    summ = dict(files=files, shards_finished=ends, curves_with_basis=len(curves),
                gp_python_mismatches=mism,
                main={str(q): agg(lambda x, q=q: x["q"] == q and x["flags"] == "") for q in qs},
                main_all=agg(lambda x: x["flags"] == ""),
                controls={str(q): agg(lambda x, q=q: x["q"] == q and x["flags"] != "") for q in qs},
                controls_all=agg(lambda x: x["flags"] != ""),
                control_flags={fl: agg(lambda x, fl=fl: x["flags"] == fl) for fl in sorted({x["flags"] for x in rows if x["flags"]})},
                not_tested={"%d|%s" % k: len(v) for k, v in sorted(other.items())},
                failing_items=[dict(N=x["N"], cls=x["cls"], q=x["q"], flags=x["flags"], primes=x["primes"], bad=x["bad"],
                                    d0fail=x["d0fail"], d1fail=x["d1fail"], model=x["model"], explicit_bad=x["explicit_bad"])
                               for x in rows if x["quadfail"] or x["d0fail"] or x["d1fail"] or not x["model"] or x["explicit_fail"]])
    json.dump(summ, open("data/s16_b_d/summary%s.json" % TAG, "w"), indent=1)
    print(json.dumps({k: summ[k] for k in ("shards_finished", "curves_with_basis", "gp_python_mismatches", "main", "main_all", "controls_all", "control_flags", "not_tested")}, indent=1))
    print("failing items:", len(summ["failing_items"]))
    for x in summ["failing_items"][:40]: print(x)

if __name__ == "__main__":
    main()
