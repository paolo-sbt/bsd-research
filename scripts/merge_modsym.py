#!/usr/bin/env python3
"""Merge data/modsym/*.csv into data/modsym_classes.csv (latest successful row per class)
and write data/modsym_summary.json."""
import csv, glob, json, collections
best = {}
for f in sorted(glob.glob("data/modsym/*.csv")):
    for r in csv.DictReader(open(f)):
        key = (int(r["conductor"]), r["class"])
        if key not in best or best[key]["symbol_0_oo_plus"].startswith("error"):
            best[key] = r
rows = [best[k] for k in sorted(best)]
with open("data/modsym_classes.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
# "nonzero mod <l>: <value>" rows (scripts/modsym_kernel.py) prove the symbol is non-zero and
# count as non-vanishing; only an "error" prefix marks an undecided class.
ok = [r for r in rows if not r["symbol_0_oo_plus"].startswith("error")]
s = {"classes": len(rows), "errors": len(rows) - len(ok)}
for rk in ("0", "2", "3"):
    rr = [r for r in ok if r["r_an"] == rk]
    s[f"rank{rk}"] = {"classes": len(rr), "curves": sum(int(r["curves_in_class"]) for r in rr),
                      "vanishing": sum(1 for r in rr if r["L1_vanishes_exactly"] == "1"),
                      "nonvanishing": sum(1 for r in rr if r["L1_vanishes_exactly"] == "0")}
bad = [r["representative"] for r in ok
       if (r["r_an"] == "0") != (r["L1_vanishes_exactly"] == "0")]
s["inconsistent_with_numerical_rank"] = bad
json.dump(s, open("data/modsym_summary.json", "w"), indent=1); print(json.dumps(s))
