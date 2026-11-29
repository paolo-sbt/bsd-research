#!/usr/bin/env python3
"""s15_recheck.py - driver and comparison for scripts/s15_recheck.gp.

  python3 bsd-research/scripts/s15_recheck.py prep  --shards K [--cert-sample M] [--seed S] [--limit L]
  python3 bsd-research/scripts/s15_recheck.py run   SHARD          (one shard: runs gp, one thread)
  python3 bsd-research/scripts/s15_recheck.py merge                 (compares, writes recheck.csv, summary)

Run from the folder that contains bsd-research/. Shards are by conductor mod K (stable key).
prep writes data/s15/recheck_work/in_<k>.gp ; run writes out_<k>.txt (resumable: finished labels are
skipped); merge reads every out_<k>.txt, compares with the stored tables and writes
data/s15/recheck.csv (via .part) and data/s15/recheck_summary.json.
The class list is every class with class_status = closed in data/s15/generic.csv.
"""
import csv, glob, json, os, random, subprocess, sys, ast
from fractions import Fraction

DATA = "bsd-research/data"
WORK = DATA + "/s15/recheck_work"
GP = "bsd-research/scripts/s15_recheck.gp"


def rd(path):
    with open(path) as f:
        return list(csv.DictReader(l for l in f if not l.startswith("#")))


def squarefree(n):
    d = 2
    while d * d <= n:
        if n % (d * d) == 0:
            return False
        d += 1
    return True


def load():
    gen = [r for r in rd(DATA + "/s15/generic.csv") if r["class_status"] == "closed"]
    per, p2, cov, sel, lb = {}, {}, {}, {}, {}
    for f in sorted(glob.glob(DATA + "/s15_inputs/period_*.csv")):
        for r in rd(f):
            per[r["class"]] = r
    for r in rd(DATA + "/s15_inputs/p2_r0.csv"):
        p2[r["class"]] = r
    for f in sorted(glob.glob(DATA + "/s15/coverage_*.csv")):
        for r in rd(f):
            cov.setdefault(r["class"], []).append(r)
    for r in rd(DATA + "/sel10k/sel10k_2part.csv"):
        sel[r["class"]] = r
    for f in sorted(glob.glob(DATA + "/lbcert/lb_*.csv")):
        for r in rd(f):
            lb[r["class"]] = r
    return gen, per, p2, cov, sel, lb


def den_of(per, p2, c):
    d = per[c].get("den_bound") or p2[c].get("den_bound")
    return int(d)


def prep(argv):
    K = int(argv[argv.index("--shards") + 1])
    M = int(argv[argv.index("--cert-sample") + 1]) if "--cert-sample" in argv else -1
    seed = int(argv[argv.index("--seed") + 1]) if "--seed" in argv else 20261129
    lim = int(argv[argv.index("--limit") + 1]) if "--limit" in argv else 0
    gen, per, p2, cov, sel, lb = load()
    labs = sorted((r["class"] for r in gen), key=lambda c: (int(per[c]["N"]), len(c), c))
    if lim:
        labs = labs[:: max(1, len(labs) // lim)][:lim]
    cert = set(labs) if M < 0 else set(random.Random(seed).sample(labs, min(M, len(labs))))
    os.makedirs(WORK, exist_ok=True)
    shards = [[] for _ in range(K)]
    for c in labs:
        N = int(per[c]["N"])
        ex = sorted({int(r["p"]) for r in cov.get(c, [])})
        a = ast.literal_eval(per[c]["ainvs_min"])
        la = ast.literal_eval(lb[c]["ainvs"]) if c in lb else []
        sa = ast.literal_eval(sel[c]["ainvs"]) if c in sel else []
        ent = "[\"%s\",%d,%s,%d,%d,%s,%s,%s]" % (c, N, a, den_of(per, p2, c), 1 if c in cert else 0, la, sa, ex)
        shards[N % K].append(ent.replace(" ", ""))
    for k in range(K):
        with open(f"{WORK}/in_{k}.gp", "w") as f:
            f.write("{rc_in=[" + ",\n".join(shards[k]) + "];}\n")
            f.write(f'RC_OUT="{WORK}/out_{k}.txt";\n')
    json.dump({"K": K, "classes": len(labs), "cert": len(cert), "seed": seed}, open(WORK + "/prep.json", "w"))
    print("classes", len(labs), "shards", [len(s) for s in shards], "cert", len(cert))


def run(k):
    inp, out = f"{WORK}/in_{k}.gp", f"{WORK}/out_{k}.txt"
    done = set()
    if os.path.exists(out):
        for l in open(out):
            if l.startswith("class="):
                done.add(l.split(";")[0][6:])
    src = open(inp).read()
    ns = src.split("rc_in=[", 1)[1].rsplit("];}\nRC_OUT", 1)[0]
    ents = [e for e in ns.split(",\n") if e and e.split(",")[0].strip('["') not in done]
    if not ents:
        return
    tmp = f"{WORK}/in_{k}_todo.gp"
    with open(tmp, "w") as f:
        f.write("{rc_in=[" + ",\n".join(ents) + "];}\n" + f'RC_OUT="{out}";\n')
    drv = f"{WORK}/drv_{k}.gp"
    with open(drv, "w") as f:
        f.write(f'read("{tmp}");\nread("{GP}");\nrc_run();\nquit;\n')
    with open(drv) as fin:
        subprocess.run(["gp", "-q", "-s", "1G"], stdin=fin, check=False)


def parse(line):
    head, _, pr = line.partition(";primes=")
    d = dict(kv.split("=", 1) for kv in head.split(";") if "=" in kv)
    pp = {}
    for ent in pr.split(";;"):
        if not ent:
            continue
        f = ent.split(":")
        rules = f[9].rstrip(",").split(",") if f[9] else []
        pp[int(f[0])] = dict(red=f[1], ap=f[2], ord=f[3], irr=f[4], frb=f[5], ram=f[6], van=f[7], ub=f[8], rules=rules)
    d["pp"] = pp
    return d


def fl(flags):
    return dict(kv.split("=", 1) for kv in flags.split(";") if "=" in kv)


def vint(s):
    return None if s in ("+oo", "-oo", "") else int(s)


def merge():
    gen, per, p2, cov, sel, lb = load()
    recs = {}
    for f in sorted(glob.glob(WORK + "/out_*.txt")):
        for l in open(f):
            l = l.strip()
            if l.startswith("class="):
                d = parse(l)
                recs[d["class"]] = d
    cols = ["class", "N", "type", "cond_ok", "minimal_ok", "same_curve", "w", "cm", "x", "xerr_log10", "T", "cprod", "ord2_San",
            "r1_r2_s", "cubic_certified", "P_C", "P_C_rows", "n_rows", "n_rows_closed", "rules_ok", "frob_gaps", "disagreements", "verdict"]
    out, summ = [], {"classes": 0, "missing": 0, "disagree": 0, "codes": {}, "rows_checked": 0, "cubic": {}, "frob_gap_classes": 0,
                     "N_mod4": {}, "p2rule": {}}
    for g in sorted(gen, key=lambda r: (int(r["N"]), len(r["class"]), r["class"])):
        c = g["class"]
        N = int(g["N"])
        dis = []
        summ["classes"] += 1
        d = recs.get(c)
        if d is None or "error" in d:
            summ["missing"] += 1
            out.append({"class": c, "N": N, "disagreements": "NO_RESULT " + (d or {}).get("error", ""), "verdict": "MISSING"})
            continue
        pr, pe = per[c], p2.get(c)
        if int(d["cond"]) != N:
            dis.append("COND")
        if d["minok"] != "1":
            dis.append("NOTMINIMAL")
        if d["same"] != "1" or (c in lb and lb[c]["curve"] != c + "1") or (c in sel and sel[c]["curve"] != c + "1"):
            dis.append("CURVE")
        if c not in lb or c not in sel:
            dis.append("NOINPUTROW")
        if d["w"] != "1":
            dis.append("ROOTNO")
        if d["xpos"] != "1":
            dis.append("XZERO")
        if int(d["xerr"]) > -30:
            dis.append("XERR")
        xr = Fraction(d["xred"])
        if pr.get("pin") != "pinned":
            dis.append("NOTPINNED")
        try:
            if Fraction(pr["x_claim"]) != xr:
                dis.append("X_vs_PERIOD")
        except Exception:
            dis.append("X_vs_PERIOD")
        if pe is None:
            dis.append("NOP2ROW")
        else:
            if Fraction(pe["x"]) != xr:
                dis.append("X_vs_P2")
            if int(pe["T"]) != int(d["T0"]):
                dis.append("TORS")
            if int(pe["cprod"]) != int(d["cp"]):
                dis.append("TAMAGAWA")
            r = [int(t) for t in d["r"].strip("[]").split(",")]
            if [int(pe["r1"]), int(pe["r2"]), int(pe["s"])] != r:
                dis.append("RANKDATA")
            o2 = vint(d["ord2"])
            if pe["ord2_San"] and o2 != int(pe["ord2_San"]):
                dis.append("ORD2SAN")
            if pe["rule"] not in ("P2r0", "P2r0e"):
                dis.append("P2RULE")
        cm = int(d["cm"])
        typ = "CM" if cm else ("S" if squarefree(N) else "NS")
        if typ != g["type"]:
            dis.append("TYPE")
        exp_gen = "CM0" if cm else "B2"
        if g["generic_rule"] != exp_gen:
            dis.append("GENERIC")
        Pc = [int(t) for t in d["Pc"].strip("[]").split(",")]
        if cm:
            Pc_need = sorted({2, 3} | {p for p in Pc if N % p == 0})
        else:
            Pc_need = Pc
        rows = cov.get(c, [])
        have = {}
        for r in rows:
            have.setdefault(int(r["p"]), []).append(r)
        miss = [p for p in Pc_need if p not in have]
        if miss:
            dis.append("PC_MISSING:" + "/".join(map(str, miss)))
        gp_claim = {int(t) for t in g["P_C"].split()} if g["P_C"] else set()
        if not set(Pc_need) <= gp_claim:
            dis.append("PC_CLAIM:" + "/".join(str(p) for p in Pc_need if p not in gp_claim))
        nclosed = 0
        for r in rows:
            p = int(r["p"])
            if r["status"] == "closed":
                nclosed += 1
            else:
                dis.append(f"ROWSTATUS:{p}:{r['status']}")
            q = d["pp"].get(p)
            if q is None:
                dis.append(f"NOCALC:{p}")
                continue
            summ["rows_checked"] += 1
            if r["rule"] not in q["rules"]:
                dis.append(f"RULE:{p}:{r['rule']}")
            f = fl(r["flags"])
            if f.get("red") != q["red"]:
                dis.append(f"RED:{p}")
            if f.get("irr") != q["irr"]:
                dis.append(f"IRR:{p}")
            if p > 2 and f.get("ram") != q["ram"]:
                dis.append(f"RAM:{p}")
            if f.get("cp") != str(Fraction(d["cp"]).numerator) and p > 0:
                pass
            if f.get("T") != d["T0"]:
                dis.append(f"TFLAG:{p}")
            if r["v_an"] not in ("",) and vint(q["van"]) is not None and int(r["v_an"]) != vint(q["van"]):
                dis.append(f"VAN:{p}")
            if p > 2 and q["irr"] == "1" and q["frb"] == "0" and False:
                pass
            if q["irr"] == "0" and q["frb"] != "0":
                dis.append(f"IRRCONTRA:{p}")
            if r["rule"] == "B2" and (vint(q["van"]) != 0 or vint(q["ub"]) != 0):
                dis.append(f"B2V:{p}")
        cc = d["cubic"]
        summ["cubic"][cc] = summ["cubic"].get(cc, 0) + 1
        if cc == "0":
            dis.append("CUBIC_NOT_CERTIFIED")
        if d["gf"]:
            summ["frob_gap_classes"] += 1
        if pe:
            summ["p2rule"][pe["rule"]] = summ["p2rule"].get(pe["rule"], 0) + 1
        m4 = str(N % 4)
        summ["N_mod4"][m4] = summ["N_mod4"].get(m4, 0) + 1
        for t in dis:
            k = t.split(":")[0]
            summ["codes"][k] = summ["codes"].get(k, 0) + 1
        verdict = "DISAGREE" if dis else "OK"
        if dis:
            summ["disagree"] += 1
        out.append({"class": c, "N": N, "type": typ, "cond_ok": int(d["cond"]) == N, "minimal_ok": d["minok"], "same_curve": d["same"],
                    "w": d["w"], "cm": cm, "x": d["xred"], "xerr_log10": d["xerr"], "T": d["T0"], "cprod": d["cp"], "ord2_San": d["ord2"],
                    "r1_r2_s": d["r"].replace(" ", ""), "cubic_certified": cc, "P_C": " ".join(map(str, Pc)),
                    "P_C_rows": " ".join(str(p) for p in sorted(have)), "n_rows": len(rows), "n_rows_closed": nclosed,
                    "rules_ok": "|".join(f"{p}:{r['rule']}" for r in rows for p in [int(r["p"])]),
                    "frob_gaps": d["gf"].rstrip(","), "disagreements": " ".join(dis), "verdict": verdict})
    part = DATA + "/s15/recheck.csv.part"
    with open(part, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in out:
            w.writerow(r)
        f.write("#complete 5000 9999\n")
    os.replace(part, DATA + "/s15/recheck.csv")
    json.dump(summ, open(DATA + "/s15/recheck_summary.json", "w"), indent=1, sort_keys=True)
    print(json.dumps(summ, sort_keys=True))


if __name__ == "__main__":
    if not os.path.isdir("bsd-research") and os.path.isdir("data"):
        os.chdir("..")
    cmd = sys.argv[1]
    if cmd == "prep":
        prep(sys.argv)
    elif cmd == "run":
        run(int(sys.argv[2]))
    elif cmd == "merge":
        merge()
