#!/usr/bin/env python3
"""Merge CE.CM shards into data/cm/cm_all.csv, write flagged rows and a summary json.
Usage: cm_summarize.py   (run from the repository root bsd-research/)"""
import glob, json, collections
H = ["fam","k","ainvs","N","rootno","tors","tam","r_lo","r_hi","sha2","npts","reg","r_an","lstar","omega","sha_an","sha_round","sha_err","sha_square","ms_symbol","flags"]
rows = []
for f in sorted(glob.glob("data/cm/shards/*.txt")):
    for l in open(f):
        l = l.rstrip("\n")
        if l:
            rows.append(l.split(";"))
rows = [r for r in rows if len(r) == len(H)]
with open("data/cm/cm_all.csv", "w") as fh:
    fh.write(";".join(H) + "\n")
    for r in rows: fh.write(";".join(r) + "\n")
fl = [r for r in rows if r[-1].strip()]
with open("data/cm/cm_flagged.csv", "w") as fh:
    for r in fl: fh.write(";".join(r) + "\n")
S = collections.Counter(); 
for r in rows:
    S[(r[0], "total")] += 1
    for t in r[-1].split(): S[(r[0], t)] += 1
    S[(r[0], "r_an=%s" % r[12])] += 1
    if r[7] == r[8] and r[7] == r[12]: S[(r[0], "rank_equals_ran_proven_by_points_vs_2Selmer")] += 1
json.dump({f"{a}:{b}": c for (a, b), c in sorted(S.items())}, open("data/cm/summary.json", "w"), indent=1)
print(json.dumps({f"{a}:{b}": c for (a, b), c in sorted(S.items())}, indent=1))
