#!/usr/bin/env python3
"""Merge data/modsym/part_*.csv into data/modsym_rank_ge2.csv and print a summary."""
import csv, glob, json, collections
rows = [r for f in sorted(glob.glob("data/modsym/part_*.csv")) for r in csv.DictReader(open(f))]
rows.sort(key=lambda r: (int(r["conductor"]), r["label"]))
with open("data/modsym_rank_ge2.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
c = collections.Counter((r["r_an"], r["L1_vanishes_exactly"]) for r in rows)
s = {"curves": len(rows), "by_(r_an,vanishes)": {f"{a},{b}": n for (a, b), n in sorted(c.items())},
     "errors": sum(1 for r in rows if r["symbol_0_oo_plus"].startswith("error"))}
json.dump(s, open("data/modsym_summary.json", "w"), indent=1); print(json.dumps(s))
