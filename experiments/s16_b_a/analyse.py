#!/usr/bin/env python3
"""analyse.py FILE... : reads the output lines of mt2.gp, checks G0, A1, A2 (as stated) and A2' (with the
factor n_l), writes items.csv and summary.json into data/s16_b_a/ when --write is given.
Run from the bsd-research directory."""
import sys, json, csv, ast
from fractions import Fraction
from collections import Counter, defaultdict

KAPPAS = [Fraction(a, b) * s for a, b in [(1, 1), (2, 1), (1, 2), (4, 1), (1, 4)] for s in (1, -1)]

def main():
    write = "--write" in sys.argv
    files = [f for f in sys.argv[1:] if not f.startswith("--")]
    nlo = min([int(a[6:]) for a in sys.argv if a.startswith("--nlo=")] + [10**9]) if any(a.startswith("--nlo=") for a in sys.argv) else 0
    curves = {}; items = []; cstat = Counter(); ended = set()
    for f in files:
        for line in open(f):
            p = line.rstrip("\n").split("|")
            if p[0] == "C":
                key = (int(p[1]), p[2])
                if p[3] != "ok":
                    cstat[p[3]] += 1; curves[key] = {"status": p[3]}; continue
                d = dict(x.split("=", 1) for x in p[4:])
                curves[key] = {"status": "ok", "tors": int(d["tors"]), "tam": int(d["tam"]),
                               "sha": int(round(float(d["sha"]))), "sg": int(d["sgdisc"]), "c": d["c"],
                               "lcmc": int(d["lcmc"]), "mu0": d["mu0"], "basis": d["basis"]}
                cstat["ok"] += 1
            elif p[0] == "I":
                items.append(p)
            elif p[0] == "E":
                ended.add((int(p[1]), p[2]))
            elif p[0] in ("END",) or not line.strip() or "Warning: increasing stack size" in line:
                pass
            else:
                cstat["otherline"] += 1
                print("UNPARSED:", f, line[:200].rstrip())
    out = []; S = Counter(); fails = defaultdict(list)
    kap_as_stated = Counter(); kap_nl = Counter(); calib = {1: [], -1: []}; PQ = defaultdict(Counter); CURV_NZ = set()
    items = [p for p in items if int(p[1]) >= nlo]
    if nlo:
        cstat = Counter(v["status"] for k, v in curves.items() if k[0] >= nlo)
        ended = set(k for k in ended if k[0] >= nlo)
    for p in items:
        N, cls, l, q, k, al, fl, st = int(p[1]), p[2], int(p[3]), int(p[4]), int(p[5]), int(p[6]), p[7], p[8]
        cv = curves[(N, cls)]; qk = q ** k; nl = l + 1 - al
        row = {"N": N, "cls": cls, "l": l, "q": q, "k": k, "a_l": al, "n_l": nl, "flags": fl, "status": st}
        if st == "den":
            S["den"] += 1; row["status"] = "den"; out.append(row); continue
        t = ast.literal_eval(p[9]); h = ast.literal_eval(p[10]); mult = ast.literal_eval(p[11])
        row.update(t0=t[0], t1=t[1], t2=t[2], h1=h[0], h2=h[1], h12=h[2], h1m2=h[3], mult=" ".join(map(str, mult)))
        S["items"] += 1
        # A1 (hypothesis: q does not divide torsion)
        hypA1 = "T" not in fl
        a1ok = (t[0] == 0 and t[1] == 0)
        row["A1"] = int(a1ok)
        if hypA1:
            S["A1_tested"] += 1
            if not a1ok: S["A1_fail"] += 1; fails["A1"].append(row)
        else:
            S["A1_outside_hyp"] += 1
            if not a1ok: S["A1_fail_outside_hyp"] += 1
        # heights
        if min(h) < 0:
            row["G0"] = ""; row["A2n"] = ""; S["height_undefined(q|c*o)"] += 1; out.append(row); continue
        g0 = (h[2] + h[3] - 2 * h[0] - 2 * h[1]) % qk == 0
        row["G0"] = int(g0); S["G0_tested"] += 1
        if not g0: S["G0_fail"] += 1; fails["G0"].append(row)
        H12 = (h[2] - h[0] - h[1]) % qk
        det = (4 * h[0] * h[1] - H12 * H12) % qk
        row["det"] = det
        hyp = (fl == "") and (cv["sha"] % q != 0)
        if not hyp:
            S["A2_outside_hyp"] += 1
        Sn, Sd = cv["sha"] * cv["tam"], cv["tors"] ** 2
        if Sd % q == 0 or not hyp:
            row["A2n"] = ""
            if Sd % q != 0:     # control outside the hypotheses (q | N or q | Sha_an), heights defined
                cinf = 2 if cv["sg"] > 0 else 1
                b0 = Sn * pow(Sd, -1, qk) * det % qk
                okc = (2 * t[2] - cinf * nl * b0) % qk == 0
                S["control_%s_tested" % fl] += 1
                if b0 != 0: S["control_%s_rhs_nonzero" % fl] += 1
                if not okc: S["control_%s_fail" % fl] += 1; fails["control"].append(row)
                row["A2n"] = "c%d" % int(okc)
            out.append(row); continue
        base = Sn * pow(Sd, -1, qk) * det % qk
        row["rhs_base"] = base
        S["A2_tested"] += 1
        nz = base % q != 0   # unit right-hand side
        if base != 0: S["A2_rhs_nonzero"] += 1
        if nz: S["A2_rhs_unit"] += 1
        okk = []
        for kp in KAPPAS:
            if kp.denominator % q == 0: continue
            kv = kp.numerator * pow(kp.denominator, -1, qk)
            if base != 0 and (t[2] - kv * base) % qk == 0: kap_as_stated["sg%+d:%s" % (cv["sg"], kp)] += 1
            if base != 0 and (t[2] - kv * nl * base) % qk == 0: kap_nl["sg%+d:%s" % (cv["sg"], kp)] += 1; okk.append(str(kp))
        cinf = 2 if cv["sg"] > 0 else 1
        if base != 0: S["A2_rhs_nonzero_sg%+d" % cv["sg"]] += 1
        a2n = (2 * t[2] - cinf * nl * base) % qk == 0      # kappa = c_inf/2 for the symbol of msfromell
        a2s = (t[2] - base) % qk == 0           # as stated, kappa = 1
        row["A2n"] = int(a2n); row["A2_as_stated_k1"] = int(a2s)
        if base != 0 and len(calib[cv["sg"]]) < 50: calib[cv["sg"]].append((N, cls, l, q, okk))
        if not a2n: S["A2n_fail"] += 1; fails["A2n"].append(row)
        tag = "q%d^%d" % (q, k)
        PQ[tag]["tested"] += 1
        if base != 0: PQ[tag]["rhs_nonzero"] += 1
        if base != 0 and a2n: PQ[tag]["pass_rhs_nonzero"] += 1
        if not a2n: PQ[tag]["fail"] += 1
        if base != 0 and not a2s: PQ[tag]["as_stated_kappa1_fail"] += 1
        if base != 0: CURV_NZ.add((N, cls))
        if base != 0 and a2n: S["A2n_pass_rhs_nonzero"] += 1
        if base != 0 and not a2s: S["A2_as_stated_fail_rhs_nonzero(k=1)"] += 1
        if base != 0:
            import math
            S["log10_chance_x1000"] += int(round(1000 * k * math.log10(q)))
        out.append(row)
    summ = {"files": len(files), "curves": dict(cstat), "curves_completed": len(ended), "counts": dict(S),
            "kappa_hits_as_stated(no n_l)": dict(kap_as_stated), "kappa_hits_with_n_l": dict(kap_nl),
            "calibration_first_50_by_sign_of_disc": {str(sg): {kp: sum(1 for c in calib[sg] if kp in c[4]) for kp in map(str, KAPPAS)} for sg in calib},
            "by_modulus": {k: dict(v) for k, v in sorted(PQ.items())}, "curves_with_nonzero_item": len(CURV_NZ),
            "evidence_log10_chance": -S["log10_chance_x1000"] / 1000.0,
            "n_fail": {k: len(v) for k, v in fails.items()}}
    print(json.dumps(summ, indent=1))
    for k, v in fails.items():
        for r in v[:15]: print("FAIL", k, r)
    if write:
        cols = ["N", "cls", "l", "q", "k", "a_l", "n_l", "flags", "status", "t0", "t1", "t2", "h1", "h2", "h12", "h1m2",
                "mult", "det", "rhs_base", "A1", "G0", "A2n", "A2_as_stated_k1"]
        with open("data/s16_b_a/items.csv", "w", newline="") as fo:
            w = csv.DictWriter(fo, fieldnames=cols, extrasaction="ignore"); w.writeheader()
            for r in sorted(out, key=lambda r: (r["N"], r["cls"], r["l"], r["q"])): w.writerow(r)
        with open("data/s16_b_a/curves.csv", "w", newline="") as fo:
            w = csv.writer(fo); w.writerow(["N", "cls", "status", "tors", "tam", "sha", "sgdisc", "c_mult", "basis"])
            for (N, c), d in sorted(curves.items()):
                w.writerow([N, c, d["status"], d.get("tors", ""), d.get("tam", ""), d.get("sha", ""), d.get("sg", ""), d.get("c", ""), d.get("basis", "")])
        summ["failures"] = {k: v[:200] for k, v in fails.items()}
        json.dump(summ, open("data/s16_b_a/summary.json", "w"), indent=1)

main()
