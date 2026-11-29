# Extension, part B: summary of the tables h_*.txt (sums delta_k(l) modulo q^k), paths relative to this file.
# usage: analyze_h.py [PATTERN]   default "h_sha25_*.txt"; calibration: analyze_h.py "h_cal*.txt"
import glob, os, sys, collections
from fractions import Fraction
here = os.path.dirname(os.path.abspath(__file__))
PAT = sys.argv[1] if len(sys.argv) > 1 else "h_sha25_*.txt"
C = {}; H = {}; warn = []; rep = [0, 0]
for fn in sorted(glob.glob(os.path.join(here, PAT))):
    for ln in open(fn):
        p = ln.replace(" E-", "E-").split()
        if not p: continue
        if p[0] == "C" and p[3] != "NOBASIS": C[(p[1], p[2])] = dict(tors=int(p[4]), tam=int(p[5]), sha=int(p[6]), comp=int(p[7]))
        elif p[0] == "H":
            key = (p[1], p[2], p[3], p[4])
            if key in H:
                rep[0] += 1
                if H[key][:6] != p[5:11]: rep[1] += 1
            else: H[key] = p[5:]
        elif p[0] in "RXW": warn.append(ln.strip())
def modfrac(x, m): return (x.numerator * pow(x.denominator, -1, m)) % m
t = collections.Counter(); bad = []; rows = []
mxden = 1; mxdev = 0.0
for (N, cl, q, l), v in sorted(H.items(), key=lambda kv: (int(kv[0][0]), kv[0][1], int(kv[0][3]))):
    q = int(q); nl, vl, vn, k, d, rhs, den, dev = int(v[0]), int(v[1]), int(v[2]), int(v[3]), int(v[4]), int(v[5]), int(v[6]), float(v[7])
    mxden = max(mxden, den); mxdev = max(mxdev, dev)
    c = C[(N, cl)]
    if c["tors"] % q == 0: t["skipped_q_divides_tors"] += 1; continue
    C1 = Fraction(c["comp"], 2) * c["sha"] * c["tam"] / c["tors"] ** 2
    sn = "vn0" if vn == 0 else ("vn1" if vn == 1 else "vn2+")
    if c["sha"] % q == 0:
        # EB1
        t["EB1_items_" + sn] += 1
        if d % q: t["EB1_fail_" + sn] += 1; bad.append(("EB1", N + cl, l, v))
        elif rhs > 0: t["EB1_zero_with_B_nonzero_" + sn] += 1
        if k >= 2:
            t["EB2_items_" + sn] += 1
            if d % (q * q): t["EB2_fail_" + sn] += 1; bad.append(("EB2", N + cl, l, v))
        if k >= 3 and vn == 1:
            pred = modfrac(C1 * rhs, q ** 3)
            t["EB3_items"] += 1
            if pred: t["EB3_items_predicted_nonzero"] += 1
            if d != pred: t["EB3_fail"] += 1; bad.append(("EB3", N + cl, l, v, "pred", pred))
            rows.append("%s%s l=%s n_l=%d delta_3=%d B=%d predicted=%d %s" % (N, cl, l, nl, d, rhs, pred, "ok" if d == pred else "FAIL"))
        if k >= 3 and vn != 1:
            t["k3_other_items_" + sn] += 1
            if d % (q ** 3) == 0: t["k3_other_zero_mod_q3_" + sn] += 1
    else:
        # calibration classes (q does not divide Sha_an): F1 with the frozen constant, read modulo q
        if vn >= 1:
            t["cal_items_" + sn + "_k%d" % k] += 1
            if d % q != modfrac(C1 * rhs, q): t["cal_fail_" + sn] += 1; bad.append(("cal", N + cl, l, v))
        else:
            t["cal_vn0_items"] += 1
            if d % q: t["cal_vn0_nonzero"] += 1
print("classes:", len(C), "; items:", len(H), "; max denominator", mxden, "; max distance %.3g" % mxdev)
for k in sorted(t): print("  %s = %d" % (k, t[k]))
print("EB3 items:")
for r in rows: print("  " + r)
print("items computed twice: %d ; with different values: %d" % (rep[0], rep[1]))
print("failures:", len(bad))
for b in bad: print("  ", b)
print("warning lines (R/X/W):", len(warn))
for w in warn: print("  " + w)
