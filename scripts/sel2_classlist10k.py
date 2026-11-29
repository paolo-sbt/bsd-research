#!/usr/bin/env python3
"""Consistency checks of the list of isogeny classes of conductor < 10^4.

The list used is data/bsd_verification.csv (one row per curve). Checks:
 (a) curve-by-curve equality of labels and a-invariants with Cremona's file
     data/external/ecdata/allbsd.00000-09999 (ecdata) and with the PARI elldata package
     (data/external/data/elldata, read with ellsearch(N) for every N < 10^4);
 (b) the classes with root number +1 are exactly the classes of data/modsym_classes.csv
     with root_number 1, and their r_an flag in {0, 2} matches;
 (c) distinct classes of the same conductor are not isogenous: their a_p for p < 200,
     p not dividing N, differ (a_p is an isogeny invariant);
 (d) the scope of scripts/sel2_bound10k.py (numerical r_an >= 2): the number of classes and
     their root numbers.
Light: one process, nbthreads 1, about 1 min. Output: data/sel2bound/classlist_check.json
(written as .part, then renamed). Usage (from bsd-research): python3 scripts/sel2_classlist10k.py
"""
import csv
import json
import os
import re
from collections import defaultdict

OUT = "data/sel2bound/classlist_check.json"


def norm(avec):
    return "[" + ",".join(x.strip() for x in avec.strip()[1:-1].split(",")) + "]"


def main():
    import cypari2
    pari = cypari2.Pari()
    pari.allocatemem(256 * 10**6, 1000 * 10**6)
    pari("default(nbthreads, 1)")
    pari('default(datadir, "data/external/data")')

    ours = {}
    cls = defaultdict(list)
    for r in csv.DictReader(open("data/bsd_verification.csv")):
        ours[r["label"]] = norm(r["ainvs"])
        cls[re.match(r"(\d+[a-z]+)", r["label"]).group(1)].append(r)

    cre = {}
    for line in open("data/external/ecdata/allbsd.00000-09999"):
        f = line.split()
        cre[f[0] + f[1] + f[2]] = norm(f[3])

    eld = {}
    for N in range(1, 10000):
        for e in pari(f"ellsearch({N})"):
            eld[str(e[0])] = norm(str(e[1]))

    res = {"curves_ours": len(ours), "curves_ecdata": len(cre), "curves_elldata": len(eld),
           "classes_ours": len(cls),
           "classes_ecdata": len({re.match(r"(\d+[a-z]+)", k).group(1) for k in cre}),
           "classes_elldata": len({re.match(r"(\d+[a-z]+)", k).group(1) for k in eld}),
           "ours_eq_ecdata": ours == cre, "ours_eq_elldata": ours == eld,
           "max_conductor_ours": max(int(re.match(r"\d+", c).group(0)) for c in cls)}
    res["diff_ecdata"] = sorted(set(ours.items()) ^ set(cre.items()))[:20]
    res["diff_elldata"] = sorted(set(ours.items()) ^ set(eld.items()))[:20]

    # (b) modsym_classes.csv
    ms = {r["conductor"] + r["class"]: r for r in csv.DictReader(open("data/modsym_classes.csv"))}
    plus_ours = {c for c, rs in cls.items() if rs[0]["root_number"] == "1"}
    plus_ms = {c for c, r in ms.items() if r["root_number"] == "1"}
    res["root_plus_classes_ours"] = len(plus_ours)
    res["root_plus_classes_modsym"] = len(plus_ms)
    res["root_plus_sets_equal"] = plus_ours == plus_ms
    res["root_plus_r_an_flag_mismatch"] = sorted(
        c for c in plus_ours & plus_ms if cls[c][0]["r_an"] != ms[c]["r_an"])[:20]

    # (c) non-isogeny of distinct classes of one conductor
    byN = defaultdict(list)
    for c in cls:
        byN[int(re.match(r"\d+", c).group(0))].append(c)
    primes = [int(p) for p in pari("primes([2, 199])")]
    clash = []
    for N, cs in byN.items():
        seen = {}
        for c in cs:
            E = pari.ellinit(pari(cls[c][0]["ainvs"]))
            key = tuple(int(pari.ellap(E, p)) for p in primes if N % p)
            if key in seen:
                clash.append([seen[key], c])
            seen[key] = c
    res["same_ap_pairs_within_conductor"] = clash

    # (d) scope of sel2_bound10k.py
    scope = [c for c, rs in cls.items() if int(rs[0]["r_an"]) >= 2]
    res["scope_r_an_ge_2"] = len(scope)
    res["scope_by_root"] = {w: sum(1 for c in scope if cls[c][0]["root_number"] == w)
                            for w in ("1", "-1")}
    res["scope_r_an_uniform_in_class"] = all(len({r["r_an"] for r in cls[c]}) == 1 for c in cls)
    res["gp_version"] = str(pari("version()"))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT + ".part", "w") as fh:
        json.dump(res, fh, indent=1)
    os.replace(OUT + ".part", OUT)
    print(json.dumps({k: v for k, v in res.items() if not k.startswith("diff")}))


if __name__ == "__main__":
    main()
