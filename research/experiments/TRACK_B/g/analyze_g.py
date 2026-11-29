# Summary of the tables of TRACK_B/g (paths relative to this file).
# usage: analyze_g.py [PATTERN [TABLEFILE]]   default PATTERN "t_[ds]*.txt" (first run), TABLEFILE table_g.md;
# extension, part A: analyze_g.py "t_ext_*.txt" table_ext.md
import glob, os, collections, math, sys
PAT = sys.argv[1] if len(sys.argv) > 1 else "t_[ds]*.txt"
TAB = sys.argv[2] if len(sys.argv) > 2 else "table_g.md"
ev1 = 0.0; ev2 = 0.0
here = os.path.dirname(os.path.abspath(__file__))
C = {}; S = []; I = collections.defaultdict(list); A = []; warn = []
dupS = collections.defaultdict(list)
for fn in sorted(glob.glob(os.path.join(here, PAT))):
    skip = False
    for ln in open(fn):
        p = ln.replace(" E-", "E-").split()
        if not p: continue
        if p[0] == "C":
            skip = (p[1], p[2]) in C      # class already read from an earlier file: kept only for the repeat check
            if not skip: C[(p[1], p[2])] = p[3:]
        elif p[0] == "S":
            dupS[(p[1], p[2], p[3])].append(" ".join(p[4:]))
            if not skip: S.append(p[1:])
        elif skip: continue
        elif p[0] == "I": I[(p[1], p[2], p[3])].append(p[4:])
        elif p[0] == "A": A.append(p[1:])
        elif p[0] in "RXW": warn.append(ln.strip())
out = []
out.append("class sha tors tam comp q status items nonzero zero_ok bad c1 cand_with cand_without verdict")
tot = collections.Counter(); cells = collections.defaultdict(dict); meta = {}
seen = set()
for s in S:
    key = (s[0], s[1], s[2])
    if key in seen: continue
    seen.add(key)
    N, cl, q, st, nit, nnz, nz, nbad, c1, cw, cwo = s[:11]
    c = C.get((N, cl))
    if c is None or c[0] == "NOBASIS": continue
    tors, tam, sha, comp = c[1], c[2], c[3], c[4]
    nit, nnz, nz, nbad = int(nit), int(nnz), int(nz), int(nbad)
    if st == "noprime" or nit == 0: v = "no_item"
    elif st == "hyp_sha":
        nzB = sum(1 for it in I[key] if it[3] != "0")
        allzero = all(it[2] == "0" for it in I[key])
        v = "P2_ok(delta=0 on %d items, B!=0 on %d)" % (nit, nzB) if allzero else "P2_FAIL"
        tot["P2_pairs_ok" if allzero else "P2_pairs_fail"] += 1
        tot["P2_items"] += nit; tot["P2_items_Bnonzero"] += nzB
        if allzero: ev2 += nzB * math.log10(int(q))
    elif st != "ok":
        v = "control(" + st + ")" + (" const" if nbad == 0 else " nonconst")
        if nnz: v += " with" if c1 == cw else (" without" if c1 == cwo else " neither")
    else:
        if nbad: v = "P0_FAIL"; tot["P0_fail"] += 1
        elif nnz == 0: v = "all_zero"; tot["ok_all_zero"] += 1
        else:
            tot["P0_ok_pairs"] += 1; tot["P0_nonzero_items"] += nnz; tot["P0_zero_items"] += nz
            if cw == cwo:
                v = "indistinguishable" + (" match" if c1 == cw else " MISMATCH")
                tot["indist_match" if c1 == cw else "indist_mismatch"] += 1
            elif c1 == cw:
                v = "WITH"; tot["with"] += 1; tot["with_sha" + sha] += 1; tot["with_tors" + tors] += 1; tot["with_comp" + comp] += 1
                ev1 += math.log10(int(q) - 1)
            elif c1 == cwo: v = "WITHOUT"; tot["without"] += 1; tot["without_sha" + sha] += 1
            else: v = "NEITHER"; tot["neither"] += 1
    cells[(N, cl)][q] = (c1 + "/" + cw + "/" + cwo + " " + v) if (st == "ok" and nnz) else v
    meta[(N, cl)] = (sha, tors, tam, comp)
    out.append(" ".join([N + cl, sha, tors, tam, comp, q, st, str(nit), str(nnz), str(nz), str(nbad), c1, cw, cwo, v]))
out.append("")
out.append("classes with generator: %d ; without (NOBASIS): %d" % (sum(1 for v in C.values() if v[0] != "NOBASIS"), sum(1 for v in C.values() if v[0] == "NOBASIS")))
out.append("totals: " + " ".join("%s=%d" % kv for kv in sorted(tot.items())))
out.append("P1-with evidence: -log10(chance) = %.1f (product of 1/(q-1) over the pairs marked WITH) ; P2 evidence: -log10(chance) = %.1f (q^-1 per item with delta = 0 and B != 0)" % (ev1, ev2))
rep = [k for k, v in dupS.items() if len(v) > 1]
out.append("pairs (E,q) computed twice (direct check and queue): %d ; with different summary lines: %d" % (len(rep), sum(1 for k in rep if len(set(dupS[k])) > 1)))
if A:
    out.append("recognition (A lines): %d ; max denominator %d ; max distance %.3g ; max nmax %d" % (len(A), max(int(a[5]) for a in A), max(float(a[6]) for a in A), max(int(a[4]) for a in A)))
out.append("warning lines (R/X/W): %d" % len(warn))
out += warn
print("\n".join(out))

# condensed table (markdown), one row per class; cell for a pair under the hypotheses: c1/with/without verdict
T = ["| class | Sha_an | tors | Tam | comp | q=5 | q=7 | q=11 | q=13 |", "|---|---|---|---|---|---|---|---|---|"]
for k in sorted(meta, key=lambda k: (int(meta[k][0]), int(k[0]), k[1])):
    T.append("| " + " | ".join([k[0] + k[1]] + list(meta[k]) + [cells[k].get(q, "-") for q in ("5", "7", "11", "13")]) + " |")
open(os.path.join(here, TAB), "w").write("\n".join(T) + "\n")
