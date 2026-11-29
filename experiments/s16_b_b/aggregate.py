#!/usr/bin/env python3
"""aggregate.py -- merge the shard outputs of pbsd.gp (data/s16_b_b/*.txt) into
data/s16_b_b/items.csv (best line per (label, p, tier)) and data/s16_b_b/summary.json,
and print the tables used in research/s16/TRACK_B_B.md. Run from experiments/s16_b_b."""
import glob, json, os, collections, math
D = "../../data/s16_b_b"
TIER = {"t1": 1, "t1b": 1, "t3": 3, "t2l": 2, "t2m": 2, "t2s": 2, "t2s2": 2, "t2h0": 2, "t2h1": 2, "val_direct_t2": 2, "val_direct_t3": 3, "val_direct_t1": 1}
NEED = {1: 30.0, 3: 20.0, 2: 10.0}
COLS = ["label", "N", "p", "type", "n", "r_p", "val_R", "prec_B", "rho", "sha_an", "agree_k", "agree_digits",
        "status", "B", "R", "ms", "check2"]
best = {}
for f in sorted(glob.glob(D + "/*.txt")):
    name = os.path.basename(f)[:-4]
    name = name.split(".")[0]
    if name not in TIER: continue
    for l in open(f):
        t = l.rstrip("\n").split(";")
        if len(t) != len(COLS): continue
        r = dict(zip(COLS, t)); r["tier"] = TIER[name]; r["src"] = name
        r["agree_digits"] = float(r["agree_digits"]); r["agree_k"] = int(r["agree_k"])
        k = (r["label"], int(r["p"]), r["tier"])
        o = best.get(k)
        if o is None or (r["status"] == "OK" and (o["status"] != "OK" or r["agree_digits"] > o["agree_digits"])) \
           or (o["status"] != "OK" and o["status"] != "FAIL" and r["status"] == "FAIL"):
            best[k] = r
# items where ellpadicbsd does not return Sha_an but the explicit form (recheck.gp, full precision) gives c = 1
import re
RX = {}
if os.path.exists(D + "/norm_recheck.txt"):
    for l in open(D + "/norm_recheck.txt"):
        t = l.strip().split(";")
        if t[0] != "R2": continue
        m = re.match(r"explicit=\w+:([^:]+):k=(\d+)(?::detH/R=(.*))?$", t[-1])
        if m: RX[(t[1], int(t[2]), int(t[5].split("=")[1]))] = (m.group(1), int(m.group(2)), m.group(3) or "1")
for k, r in best.items():
    r["bsd_const"] = "1"
    if r["status"] == "FAIL" and k in RX and RX[k][0] in ("1", "1,1") and RX[k][2] == "1" and (r["rho"] in ("2", "4", "1/2") or r["type"] == "ss"):
        r["status"] = "OK"; r["bsd_const"] = r["rho"] if r["type"] != "ss" else "not a scalar"; r["agree_k"] = RX[k][1]
        r["agree_digits"] = round(RX[k][1] * math.log10(int(r["p"])), 1)
        r["check2"] = r["type"] + ":" + RX[k][0] + ":k=%d" % RX[k][1] + (":detH/R=1" if r["type"] != "ss" else "")
rows = sorted(best.values(), key=lambda r: (r["tier"], int(r["N"]), r["label"], int(r["p"])))
with open(D + "/items.csv", "w") as g:
    g.write(",".join(["tier"] + COLS[:13] + ["ms", "check2", "src", "ellpadicbsd_const"]) + "\n")
    for r in rows:
        g.write(",".join(str(x).replace(",", "|") for x in [r["tier"]] + [r[c] if c != "agree_digits" else "%.1f" % r[c] for c in COLS[:13]]
                         + [r["ms"], r["check2"].replace(",", " "), r["src"], r["bsd_const"]]) + "\n")
S = {"tiers": {}}
for tier in (1, 3, 2):
    rr = [r for r in rows if r["tier"] == tier]
    comp = [r for r in rr if r["status"] in ("OK", "FAIL", "FAIL_R0")]
    ok = [r for r in comp if r["status"] == "OK"]
    full = [r for r in ok if r["agree_digits"] >= NEED[tier]]
    bytype = collections.Counter(r["type"] for r in full)
    st = collections.Counter(r["status"].split("(")[0] for r in rr)
    c2 = collections.Counter()
    for r in comp:
        c = r["check2"]
        if c == "NA": c2["not run"] += 1
        elif c.startswith("ss:"): c2["c=1" if c.startswith("ss:1,1:") else "other:" + c] += 1
        else:
            f = c.split(":")
            c2["c=1" if len(f) > 1 and f[1] == "1" and f[-1] == "detH/R=1" else "other:" + c] += 1
    S["tiers"][tier] = {"need_digits": NEED[tier], "lines": len(rr), "status": dict(st), "computed": len(comp), "ok": len(ok),
                        "fail": len(comp) - len(ok), "ok_at_required_precision": len(full), "by_type_at_required_precision": dict(bytype),
                        "min_digits_ok": min([r["agree_digits"] for r in ok], default=None),
                        "max_digits_ok": max([r["agree_digits"] for r in ok], default=None),
                        "curves": len(set(r["label"] for r in full)), "max_N": max([int(r["N"]) for r in full], default=None),
                        "primes": sorted(set(int(r["p"]) for r in full)),
                        "val_R": dict(collections.Counter(r["val_R"] for r in ok)),
                        "r_p": dict(collections.Counter(r["type"] + ":" + r["r_p"] for r in comp)),
                        "check2": dict(c2),
                        "ok_only_in_explicit_form": sorted(r["label"] + "@" + r["p"] + ":ellpadicbsd/R_p=" + r["bsd_const"] for r in ok if r["bsd_const"] != "1"),
                        "cpu_s": round(sum(int(r["ms"]) for r in rr) / 1000.)}
    print("tier", tier, json.dumps(S["tiers"][tier]))
    for r in comp:
        if r["status"] != "OK": print("  NOT OK:", {c: r[c] for c in COLS[:13]})
json.dump(S, open(D + "/summary.json", "w"), indent=1, sort_keys=True)
if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        tier = int(sys.argv[1])
        print("| curve | p | type | n | r_p | v(R_p) | rho_p | agreement (p-adic digits) | decimal digits | second computation c |")
        print("|---|---|---|---|---|---|---|---|---|---|")
        for r in rows:
            if r["tier"] == tier and r["status"] in ("OK", "FAIL", "FAIL_R0"):
                c = r["check2"].split(":"); c = (c[1] if len(c) > 1 else r["check2"])
                print("| %s | %s | %s | %s | %s | %s | %s | %d | %.1f | %s |" % (r["label"], r["p"], r["type"], r["n"], r["r_p"], r["val_R"],
                      r["rho"], r["agree_k"], r["agree_digits"], c))
