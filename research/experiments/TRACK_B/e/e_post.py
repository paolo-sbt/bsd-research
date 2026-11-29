#!/usr/bin/env python3
"""e_post.py - Track B (e): reads <outdir>/*_q*.out and tests E0, E1, E2 (data for E3).

usage (from bsd-research): python3 research/experiments/TRACK_B/e/e_post.py [outdir] [prefix]
Writes <prefix>triples.tsv, <prefix>pairs.tsv, <prefix>summary.txt next to this script.
"""
import glob, itertools, os, re, sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))

def det3(m, q):
    (a, b, c), (d, e, f), (g, h, i) = m
    return (a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)) % q

def snf_diag(rows):
    """nonzero invariant factors of an integer matrix (list of rows)."""
    A = [r[:] for r in rows]
    res = []
    while True:
        best = None
        for i, r in enumerate(A):
            for j, x in enumerate(r):
                if x and (best is None or abs(x) < abs(A[best[0]][best[1]])):
                    best = (i, j)
        if best is None:
            break
        i, j = best
        p = A[i][j]
        dirty = False
        for k in range(len(A)):
            if k != i and A[k][j]:
                t = A[k][j] // p
                A[k] = [x - t * y for x, y in zip(A[k], A[i])]
                if A[k][j]:
                    dirty = True
        for k in range(len(A[i])):
            if k != j and A[i][k]:
                t = A[i][k] // p
                for r in A:
                    r[k] -= t * r[j]
                if A[i][k]:
                    dirty = True
        if dirty:
            continue
        bad = None
        for r in A:
            for k, x in enumerate(r):
                if k != j and r is not A[i] and x % p:
                    bad = r
        if bad is not None:
            A[i] = [x + y for x, y in zip(A[i], bad)]
            continue
        res.append(abs(p))
        A.pop(i)
        for r in A:
            r[j] = 0
    return res

def gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)

def parse(fn):
    d = dict(primes=[], phi={}, u={}, g={}, n={}, e0s={}, sums={}, full={}, notes=[], status="?")
    for line in open(fn):
        w = line.split()
        if not w:
            continue
        if w[0] == "HYP":
            d["label"], d["q"] = w[1], int(w[2]); d["hyp"] = line.strip()
            m = re.search(r"tam=(\d+)", line); d["tam"] = int(m.group(1))
            m = re.search(r"discsign=(-?1)", line); d["ds"] = int(m.group(1)) if m else 0
        elif w[0] in ("DROP", "FAIL"):
            d["label"], d["q"] = w[1], int(w[2]); d["status"] = w[0]; d["notes"].append(line.strip())
        elif w[0] == "PRIME":
            m = re.search(r"l=(\d+) n=(\d+) g=(\d+) phi=\[(.*?)\] u=(-?\d+)", line)
            l = int(m.group(1)); d["primes"].append(l); d["n"][l] = int(m.group(2)); d["g"][l] = int(m.group(3))
            d["phi"][l] = [int(x) for x in m.group(4).split(",")]; d["u"][l] = int(m.group(5))
        elif w[0] == "E0S":
            m = re.search(r"l=(\d+) sum=(\S+) modq=(\S+)", line); d["e0s"][int(m.group(1))] = (m.group(2), m.group(3))
        elif w[0] == "REFPAIR":
            d["refpair"] = ((int(w[3]), int(w[4])), int(w[5].split("=")[1]))
        elif w[0] == "REFTRI":
            d["reftri"] = ((int(w[3]), int(w[4]), int(w[5])), int(w[6].split("=")[1]))
        elif w[0] == "SETUP":
            d["D"] = int(re.search(r"D=(\d+)", line).group(1)); d["status"] = "RUN"
        elif w[0] == "SPOT":
            d["spot"] = line.strip()
        elif w[0] in ("SPOTBAD", "GPERR", "SUMERR"):
            d["notes"].append(line.strip())
        elif w[0] == "SUM":
            k = int(w[1]); S = tuple(int(x) for x in w[2:2 + k])
            mode = w[3 + k].split("=")[1]; vals = [int(x) for x in w[5 + k].split("=")[1].split(",")]
            (d["full"] if mode == "full" else d["sums"])[S] = vals
        elif w[0] == "TIME" and any(x.startswith(("GPERR", "SUMERR")) for x in d["notes"]):
            d["status"] = "FAIL"; d["time"] = line.strip()
        elif w[0] == "TIME":
            d["time"] = line.strip()
    return d

def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else "data/s16_b_e"
    prefix = sys.argv[2] if len(sys.argv) > 2 else ""
    files = sorted(glob.glob(os.path.join(outdir, "*_q*.out")),
                   key=lambda s: (int(re.match(r"(\d+)", os.path.basename(s)).group(1)), s))
    T = open(os.path.join(HERE, prefix + "triples.tsv"), "w")
    P = open(os.path.join(HERE, prefix + "pairs.tsv"), "w")
    S = open(os.path.join(HERE, prefix + "summary.txt"), "w")
    T.write("label\tq\tl1\tl2\tl3\tM\tdelta3\tdet3\tDelta\tDelta_over_uuu\n")
    P.write("label\tq\tkind\tprimes\tdelta\n")
    tot = dict(pairs_eq=0, e0s=0, e0s_bad=0, e0p=0, e0p_bad=0, e1=0, e1_bad=0, e1_zero=0, rel=0, rel_bad=0,
               xc=0, xc_bad=0, e3p=0, e3p_bad=0, e3p_log10=0.0, par=0, par_bad=0, drop=0, fail=0, e3_const=0, e3_tested=0)
    logp = {}
    import math
    log10p = 0.0
    anomalies = []
    for fn in files:
        d = parse(fn)
        if d["status"] != "RUN":
            tot["drop" if d["status"] == "DROP" else "fail"] += 1
            S.write("%s %s %s\n" % (d["status"], os.path.basename(fn), "; ".join(x for x in d["notes"] if x.startswith(("DROP", "FAIL")) or "overflows" in x)))
            if d["status"] != "DROP":
                anomalies.append(os.path.basename(fn) + ": " + "; ".join(x for x in d["notes"] if "overflows" in x or x.startswith("FAIL") or "SUMERR" in x))
            continue
        q, lab, L = d["q"], d["label"], d["primes"]
        Dinv = pow(d["D"], -1, q)
        dl = lambda vals: Dinv * sum((c + 1) * v for c, v in enumerate(vals)) % q
        for x in d["notes"]:
            anomalies.append(lab + " q=%d: %s" % (q, x))
        if "ok=24 of=24" not in d.get("spot", ""):
            anomalies.append(lab + " q=%d: spot check %s" % (q, d.get("spot")))
        # parity (full = 2 * half) and cross-checks against the mseval sums of e_run.gp
        for Sx, v in d["full"].items():
            tot["par"] += 1
            if [2 * x for x in d["sums"][Sx]] != v:
                tot["par_bad"] += 1; anomalies.append("%s q=%d parity fails %s" % (lab, q, Sx))
        for key in ("refpair", "reftri"):
            if key in d:
                tot["xc"] += 1
                if dl(d["sums"][d[key][0]]) != d[key][1]:
                    tot["xc_bad"] += 1; anomalies.append("%s q=%d %s mismatch" % (lab, q, key))
        for l in L:
            tot["e0s"] += 1
            v = dl(d["sums"][(l,)])
            if v != 0 or d["e0s"][l][1] != "0":
                tot["e0s_bad"] += 1; anomalies.append("%s q=%d E0 single l=%d: %d (gp %s)" % (lab, q, l, v, d["e0s"][l]))
            P.write("%s\t%d\tsingle\t%d\t%d\n" % (lab, q, l, v))
        for pr in itertools.combinations(L, 2):
            tot["e0p"] += 1
            v = dl(d["sums"][pr])
            if v != 0:
                tot["e0p_bad"] += 1; anomalies.append("%s q=%d E0 pair %s: %d" % (lab, q, pr, v))
            P.write("%s\t%d\tpair\t%d,%d\t%d\n" % (lab, q, pr[0], pr[1], v))
        Delta = {}; trip = list(itertools.combinations(L, 3)); ratio3 = set()
        for tr in trip:
            if tr not in d["sums"]:
                anomalies.append("%s q=%d missing triple %s" % (lab, q, tr)); continue
            de = dl(d["sums"][tr]); dt = det3([d["phi"][l] for l in tr], q)
            tot["e1"] += 1
            if dt == 0:
                tot["e1_zero"] += 1
            if (de == 0) != (dt == 0):
                tot["e1_bad"] += 1; anomalies.append("%s q=%d E1 fails %s delta3=%d det3=%d" % (lab, q, tr, de, dt))
            Dl = ""; r3 = ""
            if dt and de:
                Delta[tr] = de * pow(dt * dt, -1, q) % q; Dl = Delta[tr]
                uu = d["u"][tr[0]] * d["u"][tr[1]] * d["u"][tr[2]] % q
                if uu and min(d["u"][l] for l in tr) >= 0:
                    r3 = Delta[tr] * pow(uu, -1, q) % q; ratio3.add(r3)
                    if d.get("ds"):
                        pred = d["tam"] * (1 if d["ds"] > 0 else pow(2, -1, q)) % q
                        tot["e3p"] += 1
                        if r3 != pred:
                            tot["e3p_bad"] += 1; anomalies.append("%s q=%d E3prime FAILS %s: quotient %d predicted %d" % (lab, q, tr, r3, pred))
                        else:
                            tot["e3p_log10"] -= math.log10(q - 1)
            T.write("%s\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%s\t%s\n" % (lab, q, tr[0], tr[1], tr[2], tr[0] * tr[1] * tr[2], de, dt, Dl, r3))
        # E2 relations
        groups = {}
        for A, B in itertools.combinations(sorted(Delta), 2):
            groups.setdefault(tuple(sorted(A + B)), []).append((A, B))
        idx = {t: i for i, t in enumerate(sorted(Delta))}
        rows = []; nrel = 0; nbad = 0; badr = []
        for key, prs in groups.items():
            A0, B0 = prs[0]
            for A, B in prs[1:]:
                nrel += 1
                r = Delta[A0] * Delta[B0] * pow(Delta[A] * Delta[B], -1, q) % q
                if r != 1:
                    nbad += 1; badr.append(r)
                    anomalies.append("%s q=%d E2 VIOLATED: D%s D%s / (D%s D%s) = %d" % (lab, q, A0, B0, A, B, r))
                row = [0] * len(idx); row[idx[A0]] += 1; row[idx[B0]] += 1; row[idx[A]] -= 1; row[idx[B]] -= 1
                rows.append(row)
        inv = snf_diag(rows) if rows else []
        lp = sum(math.log10(gcd(x, q - 1) / (q - 1)) for x in inv)
        tot["rel"] += nrel; tot["rel_bad"] += nbad
        if nbad == 0:
            log10p += lp
        logp[(lab, q)] = lp
        if len(Delta) >= 2:
            tot["e3_tested"] += 1; tot["e3_const"] += (len(ratio3) == 1)
        tot["pairs_eq"] += 1
        S.write("RUN %s q=%d tam=%d discsign=%d primes=%s phi=%s u=%s nonzero_det=%d/%d relations=%d violated=%d indep=%d log10p=%.2f bad_ratios=%s Delta/uuu=%s %s\n" % (
            lab, q, d.get("tam", 0), d.get("ds", 0), L, [d["phi"][l] for l in L], [d["u"][l] for l in L], len(Delta), len(trip), nrel, nbad, len(inv), lp,
            sorted(set(badr)), sorted(ratio3), d.get("time", "")))
    S.write("TOTAL %s\n" % tot)
    S.write("EVIDENCE log10(chance probability, clean pairs only) = %.2f\n" % log10p)
    S.write("ANOMALIES %d\n" % len(anomalies))
    for x in anomalies:
        S.write("  " + x + "\n")
    for f in (T, P, S):
        f.close()
    print(open(os.path.join(HERE, prefix + "summary.txt")).read())

if __name__ == "__main__":
    main()
